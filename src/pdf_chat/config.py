from pathlib import Path
from typing import Optional

# Project root is 3 levels up from this file (src/pdf_chat/ -> project root)
PROJECT_ROOT = Path(__file__).parent.parent.parent

class Paths:
    """Centralized path management for the application."""
    
    @staticmethod
    def get_data_dir() -> Path:
        """Get the data directory path."""
        return PROJECT_ROOT / "data"
    
    @staticmethod
    def get_pdf_dir() -> Path:
        """Get the PDF directory path."""
        return Paths.get_data_dir() / "pdf"
    
    @staticmethod
    def get_markdown_dir() -> Path:
        """Get the markdown output directory path."""
        return Paths.get_data_dir() / "md/"
    
    @staticmethod
    def ensure_directories_exist() -> None:
        """Ensure all required directories exist."""
        paths = [
            Paths.get_data_dir(),
            Paths.get_pdf_dir(),
            Paths.get_markdown_dir()
        ]
        for path in paths:
            path.mkdir(parents=True, exist_ok=True)

# Ensure directories exist when this module is imported
Paths.ensure_directories_exist()
