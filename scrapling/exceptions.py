"""Custom exceptions for the scrapling parser."""


class UnknownDirectionError(Exception):
    """Raised when the direction cannot be inferred from the HTML."""
    
    def __init__(self, message: str = "Could not determine ferry direction from HTML"):
        super().__init__(message)


class ValidationError(Exception):
    """Raised when a ferry row fails validation."""
    
    def __init__(self, message: str, row_data: dict):
        super().__init__(message)
        self.row_data = row_data


class ParsingError(Exception):
    """Raised when HTML parsing fails."""
    
    def __init__(self, message: str, html_snippet: str = ""):
        super().__init__(message)
        self.html_snippet = html_snippet 