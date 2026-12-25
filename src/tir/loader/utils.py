""" utils function for animationloader.py/convert_dict_to_animation_model() function """

from ..models.text_segment import TextSegment
from ..models.frame import Frame
from ..models.animation import Animation

def create_text_segment(segments: list) -> tuple[TextSegment, ...]:
    """ get a segments dict and return a list of TextSegment model """

    # text segment list
    text_segment_list = []

    for segment in segments:
        # assign
        text_segment = TextSegment(
            content=segment["content"],
            foreground=segment.get("foreground"),
            background=segment.get("background")
        )

        # add the text_segment to the text_segment_list
        text_segment_list.append(text_segment)

    # convert text_segment_list to tuple type
    text_segment_tuple = tuple(text_segment_list)

    return text_segment_tuple

def create_frame(duration: int, text_segments: tuple) -> Frame:
    """ this function get duration and textsegments to assign a Frame model """

    # assign a Frame model
    frame = Frame(text_segments=text_segments, duration=duration)

    # return Frame model
    return frame

def create_animation(frames: tuple) -> Animation:
    """ get a frames and assign an animation model """

    # assign animation model
    animation = Animation(frames=frames)

    # return the animation model
    return animation
