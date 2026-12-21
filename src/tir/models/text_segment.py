"""
Purpose: Define the TextSegment class
Class: TextSegment
Usage: Used to store text content, color information
"""

class TextSegment:
    def __init__(
        self,
        content: str,
        foreground: tuple[int, int, int] | None = None,
        background: tuple[int, int, int] | None = None
        ):

        self.content = content
        self.foreground = foreground
        self.background = background
