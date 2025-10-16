"""Prompt Manager - A simple app to manage and copy prompts."""

import reflex as rx
from .frontend import header_section, main_content
from .styles import LAYOUT


def index() -> rx.Component:
    """The main prompt manager page."""
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            header_section(),
            main_content(),
            spacing="4",
            width="100%",
            align="center",
            min_height=LAYOUT["min_height"],
            padding=LAYOUT["container_padding"]
        ),
        max_width=LAYOUT["max_width"]
    )


app = rx.App()
app.add_page(index, title="Prompt Manager")
