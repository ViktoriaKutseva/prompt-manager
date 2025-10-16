"""Backend logic for the Prompt Manager application."""

import reflex as rx
from typing import List, Dict


# Static prompt data
PROMPTS_DATA = [
    {
        "id": 0,
        "title": "Code Review Prompt",
        "preview": "Please review this code for code quality, performance, security...",
        "content": "Please review this code for:\n- Code quality and best practices\n- Performance optimizations\n- Security vulnerabilities\n- Maintainability improvements\n\nProvide specific suggestions with examples."
    },
    {
        "id": 1,
        "title": "Bug Analysis Prompt",
        "preview": "Analyze this bug report: identify root cause, suggest fixes...",
        "content": "Analyze this bug report:\n1. Identify the root cause\n2. Suggest potential fixes\n3. Recommend prevention strategies\n4. Estimate impact and urgency\n\nProvide a detailed technical analysis."
    },
    {
        "id": 2,
        "title": "Documentation Writer",
        "preview": "Create comprehensive documentation with examples...",
        "content": "Create comprehensive documentation for this code/feature:\n- Clear overview and purpose\n- Usage examples with code snippets\n- Parameter descriptions\n- Return value explanations\n- Common use cases and edge cases"
    },
    {
        "id": 3,
        "title": "Test Case Generator",
        "preview": "Generate comprehensive test cases for functionality...",
        "content": "Generate comprehensive test cases for this functionality:\n- Unit tests for individual functions\n- Integration tests for workflows\n- Edge cases and error conditions\n- Performance and load testing scenarios\n\nInclude both positive and negative test cases."
    },
    {
        "id": 4,
        "title": "Refactoring Assistant",
        "preview": "Help refactor this code to improve structure and maintainability...",
        "content": "Help refactor this code to improve:\n- Code structure and organization\n- Readability and maintainability\n- Performance and efficiency\n- Design patterns implementation\n\nProvide before/after examples with explanations."
    }
]


class State(rx.State):
    """The app state."""
    
    # Selected prompt index
    selected_prompt_id: int = -1
    
    # Copy success message
    copy_message: str = ""
    
    def select_prompt(self, prompt_id: int):
        """Select a prompt by ID."""
        self.selected_prompt_id = prompt_id
        self.copy_message = ""
    
    def copy_prompt(self, prompt_id: int):
        """Handle copying prompt to clipboard."""
        if 0 <= prompt_id < len(PROMPTS_DATA):
            self.copy_message = "✅ Copied to clipboard!"
            # For now, just show the message - clipboard access will work from the browser
    
    @rx.var
    def selected_title(self) -> str:
        """Get the title of the selected prompt."""
        if 0 <= self.selected_prompt_id < len(PROMPTS_DATA):
            return PROMPTS_DATA[self.selected_prompt_id]["title"]
        return ""
    
    @rx.var
    def selected_content(self) -> str:
        """Get the content of the selected prompt."""
        if 0 <= self.selected_prompt_id < len(PROMPTS_DATA):
            return PROMPTS_DATA[self.selected_prompt_id]["content"]
        return ""


def get_prompts_data() -> List[Dict]:
    """Get the prompts data for rendering."""
    return PROMPTS_DATA