"""
a frame. create by multi/single TextSegment and one duration
"""

from .text_segment import TextSegment

class Frame:
    def __init__(
            self,
            text_segments: list[TextSegment],
            duration: int
    ):
        self.text_segments = text_segments
        self.duration = duration
