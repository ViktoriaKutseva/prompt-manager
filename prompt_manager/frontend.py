"""Frontend components for the Prompt Manager application."""

import reflex as rx
from .backend import State, get_prompts_data
from .styles import COLORS, LAYOUT, get_card_style


def prompt_card(index: int, title: str, preview: str) -> rx.Component:
    """Create a prompt card component."""
    return rx.card(
        rx.vstack(
            rx.heading(
                title, 
                size="4", 
                color=COLORS["primary"],
                margin_bottom="0.5em"
            ),
            rx.text(
                preview,
                color=COLORS["secondary"],
                size="2",
                margin_bottom="1em"
            ),
            rx.hstack(
                rx.button(
                    "Select",
                    color_scheme="blue",
                    variant="outline",
                    on_click=lambda: State.select_prompt(index),
                    size="2"
                ),
                rx.button(
                    "Copy",
                    color_scheme="green", 
                    variant="solid",
                    on_click=lambda: State.copy_prompt(index),
                    size="2"
                ),
                spacing="2",
                width="100%",
                justify="end"
            ),
            spacing="2",
            align="start",
            width="100%"
        ),
        class_name=rx.cond(
            State.selected_prompt_id == index,
            get_card_style(True),
            get_card_style(False)
        ),
        padding=LAYOUT["card_padding"],
        width="100%",
        cursor="pointer",
        on_click=lambda: State.select_prompt(index)
    )


def header_section() -> rx.Component:
    """Create the main header section."""
    return rx.vstack(
        rx.heading(
            "Prompt Manager",
            size="8",
            color=COLORS["primary"],
            margin_bottom="1em"
        ),
        rx.text(
            "Select and copy useful prompts for your workflow",
            size="4",
            color=COLORS["secondary"],
            margin_bottom="2em"
        ),
        spacing="3",
        align="center"
    )


def prompt_list_section() -> rx.Component:
    """Create the left column with the list of prompts."""
    prompts_data = get_prompts_data()
    
    return rx.vstack(
        rx.heading("Available Prompts", size="5", margin_bottom="1em"),
        rx.vstack(
            *[prompt_card(prompt["id"], prompt["title"], prompt["preview"]) 
              for prompt in prompts_data],
            spacing="3",
            width="100%"
        ),
        width=LAYOUT["left_column_width"],
        align="start"
    )


def prompt_detail_section() -> rx.Component:
    """Create the right column with prompt details."""
    return rx.vstack(
        rx.cond(
            State.selected_prompt_id >= 0,
            rx.card(
                rx.vstack(
                    rx.heading("Selected Prompt", size="5", margin_bottom="1em"),
                    rx.text(
                        State.selected_title,
                        size="4",
                        weight="bold",
                        color=COLORS["primary"],
                        margin_bottom="0.5em"
                    ),
                    rx.text_area(
                        value=State.selected_content,
                        placeholder="No prompt selected",
                        height=LAYOUT["textarea_height"],
                        width="100%",
                        resize="vertical",
                        margin_bottom="1em",
                        read_only=True
                    ),
                    rx.hstack(
                        rx.button(
                            "Copy Full Prompt",
                            color_scheme="green",
                            size="3",
                            on_click=lambda: State.copy_prompt(State.selected_prompt_id)
                        ),
                        rx.cond(
                            State.copy_message != "",
                            rx.text(
                                State.copy_message,
                                color=COLORS["success"],
                                size="3"
                            ),
                            rx.text("")
                        ),
                        align="center",
                        spacing="3"
                    ),
                    spacing="3",
                    align="start",
                    width="100%"
                ),
                padding=LAYOUT["detail_card_padding"],
                width="100%"
            ),
            rx.card(
                rx.center(
                    rx.text(
                        "Select a prompt to view details",
                        color=rx.color("gray", 9),
                        size="4"
                    ),
                    height=LAYOUT["textarea_height"]
                ),
                padding=LAYOUT["detail_card_padding"],
                width="100%"
            )
        ),
        width=LAYOUT["right_column_width"],
        align="start"
    )


def main_content() -> rx.Component:
    """Create the main content area with two columns."""
    return rx.hstack(
        prompt_list_section(),
        prompt_detail_section(),
        spacing="4",
        width="100%",
        align="start"
    )