"""
An animation consists of one or more frames.
"""

from .frame import Frame

class Animation:
    def __init__(
            self,
            frames: tuple[Frame, ...]
    ):
        self.frames = frames
