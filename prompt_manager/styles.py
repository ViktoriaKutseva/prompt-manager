"""Styling utilities and constants for the Prompt Manager application."""

import reflex as rx
from typing import Dict, Any


# Color scheme constants
COLORS = {
    "primary": rx.color("blue", 9),
    "secondary": rx.color("gray", 11),
    "success": rx.color("green", 9),
    "border_default": "border-gray-300",
    "border_selected": "border-blue-500 border-2 bg-blue-50",
    "border_hover": "hover:border-blue-300"
}

# Spacing constants
SPACING = {
    "small": "2",
    "medium": "3", 
    "large": "4"
}

# Component sizes
SIZES = {
    "button_small": "2",
    "button_medium": "3",
    "heading_main": "8",
    "heading_section": "5",
    "heading_card": "4",
    "text_body": "4",
    "text_small": "2"
}

# Layout constants
LAYOUT = {
    "max_width": "1200px",
    "left_column_width": "45%",
    "right_column_width": "55%",
    "textarea_height": "300px",
    "min_height": "85vh",
    "container_padding": "2em",
    "card_padding": "1em",
    "detail_card_padding": "1.5em"
}


def get_card_style(is_selected: bool) -> str:
    """Get the CSS class name for a card based on selection state."""
    if is_selected:
        return COLORS["border_selected"]
    return f"{COLORS['border_default']} border {COLORS['border_hover']}"


def get_button_props(color_scheme: str, variant: str = "solid", size: str | None = None) -> Dict[str, Any]:
    """Get standardized button properties."""
    props = {
        "color_scheme": color_scheme,
        "variant": variant
    }
    if size:
        props["size"] = size
    return props