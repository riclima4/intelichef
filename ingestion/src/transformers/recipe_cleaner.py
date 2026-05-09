import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class RecipeCleaner:
    """Transformer for cleaning and normalizing recipe data."""

    @staticmethod
    def clean(raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """Clean and normalize raw recipe data."""
        import re
        logger.info(f"Cleaning recipe: {raw_data.get('title', 'Unknown')}")
        
        cleaned_data = raw_data.copy()
        
        # Clean title
        if "title" in cleaned_data:
            cleaned_data["title"] = cleaned_data["title"].strip().title()
            
        # Clean instructions
        if "instructions" in cleaned_data:
            # Remove multiple newlines and normalize whitespace
            instructions = cleaned_data["instructions"]
            instructions = re.sub(r'\s+', ' ', instructions).strip()
            cleaned_data["instructions"] = instructions
            
        return cleaned_data
