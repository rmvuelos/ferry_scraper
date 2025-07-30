"""Web scraping module for ferry schedule data."""

import requests
import time
from typing import List, Dict, Optional, Tuple
from datetime import date, timedelta
from bs4 import BeautifulSoup
from selectolax.parser import HTMLParser

from .parser import parse_schedule_html
from .models import FerryDirection, FerryRow
from .exceptions import ParsingError


def format_scc_date(dt: date) -> str:
    """Format date as 'DayOfWeek,DD+Month+YYYY' for SCC URL."""
    return dt.strftime('%A,%-d+%B+%Y').replace(' 0', ' 0').replace(' ', '+')

class FerryScheduleScraper:
    """Scraper for ferry schedule website."""
    
    def __init__(self, base_url: str = "https://singaporecruise.com.sg/schedule/ferries/"):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
    
    def get_page(self, url: str) -> str:
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            raise ParsingError(f"Failed to fetch page: {e}")
    
    def build_url(self, status: str, dt: date) -> str:
        """Build the SCC schedule URL for a given status and date."""
        # Format: ...?ferry-status=departure&date=Tuesday%2C05+August+2025&time=all&terminal=all&port=all&ferry=all
        day_str = dt.strftime('%A')
        date_str = dt.strftime('%d+%B+%Y')
        url = (f"{self.base_url}/?ferry-status={status}"
               f"&date={day_str}%2C{date_str}&time=all&terminal=all&port=all&ferry=all")
        return url
    
    def scrape_arrivals(self, target_date: Optional[date] = None) -> List[FerryRow]:
        """Scrape arrival schedules for a specific date (default: today)."""
        if target_date is None:
            target_date = date.today()
        print(f"Scraping arrival schedules for {target_date}...")
        url = self.build_url('arrival', target_date)
        html = self.get_page(url)
        rows = parse_schedule_html(html, direction=FerryDirection.ARRIVAL, date_range=(target_date, target_date))
        print(f"Found {len(rows)} arrival schedules")
        return rows
    
    def scrape_departures(self, target_date: Optional[date] = None) -> List[FerryRow]:
        """Scrape departure schedules for a specific date (default: today)."""
        if target_date is None:
            target_date = date.today()
        print(f"Scraping departure schedules for {target_date}...")
        url = self.build_url('departure', target_date)
        html = self.get_page(url)
        rows = parse_schedule_html(html, direction=FerryDirection.DEPARTURE, date_range=(target_date, target_date))
        print(f"Found {len(rows)} departure schedules")
        return rows
    
    def scrape_today(self) -> Dict[str, List[FerryRow]]:
        """Scrape both arrivals and departures for today."""
        today = date.today()
        print(f"Scraping schedules for today: {today}")
        arrivals = self.scrape_arrivals(today)
        time.sleep(2)
        departures = self.scrape_departures(today)
        return {
            "arrivals": arrivals,
            "departures": departures,
            "date": today
        }
    
    def scrape_weekly_schedule(self) -> Dict[str, List[FerryRow]]:
        today = date.today()
        end_date = today + timedelta(days=6)
        all_arrivals = []
        all_departures = []
        for i in range(7):
            d = today + timedelta(days=i)
            all_arrivals.extend(self.scrape_arrivals(d))
            time.sleep(1)
            all_departures.extend(self.scrape_departures(d))
            time.sleep(1)
        return {
            "arrivals": all_arrivals,
            "departures": all_departures,
            "date_range": (today, end_date)
        } 

    def scrape_custom_range(self, start_date: date, end_date: date) -> Dict[str, List[FerryRow]]:
        """Scrape schedules for a custom date range."""
        all_arrivals = []
        all_departures = []
        current_date = start_date
        while current_date <= end_date:
            all_arrivals.extend(self.scrape_arrivals(current_date))
            time.sleep(1)
            all_departures.extend(self.scrape_departures(current_date))
            time.sleep(1)
            current_date += timedelta(days=1)
        return {
            "arrivals": all_arrivals,
            "departures": all_departures,
            "date_range": (start_date, end_date)
        } 