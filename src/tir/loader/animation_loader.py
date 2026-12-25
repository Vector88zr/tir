"""
This module load a .anim animation file,
convert it to dict,
validate it and convert to animation,
frame and text_segment models.
"""

import json

from pathlib import Path
from typing import Any
from ..models.animation import Animation
from ..validators.animation_validator import animation_validator
from . import utils

def load_animation(path: str | Path) -> Animation:
    """
    This fuction run other function for:

    1. load and convert to dict
    3. validate
    4. convert to Animation

    form a .anim file
    """

    # load file from entry path
    animation_dict = load_animation_file(path=path)

    # validate .anim file
    validate_animation_data(animation_dict)

    # create animation model
    animation = convert_dict_to_animation(animation_dict["frames"])

    # return animation
    return animation

def load_animation_file(path: str | Path) -> dict[str, Any]:
    """ This function loads a .anim file and convert it to dict """

    anim_path = Path(path)

    # open file from path as f
    with anim_path.open("r", encoding="UTF-8") as f:
        # read file and convert it to dict type
        data = json.load(f)

    # return data (type=dict)
    return data

def validate_animation_data(data: dict) -> None :
    """ This module run a validator to validate .anim content """

    # run validator and get response
    animation_validator(data=data)

def convert_dict_to_animation(animation_data: dict) -> Animation:
    """ get a dict and assign a Animation type value """

    frames_list = []

    # create a list of text_segment objects
    for frame_data in animation_data:

        # get duration of frame
        duration = frame_data["duration"]

        # segment list
        segments_list = []

        # get segments of frame
        segments_tuple = utils.create_text_segment(segments=frame_data["segments"])

        # give parameters and get a frame object
        frame_model = utils.create_frame(
            duration=duration,
            text_segments=segments_tuple
        )

        # add the frame to frames_list
        frames_list.append(frame_model)

    # convert frames_list to tuple
    frames_tuple = tuple(frames_list)

    # assign an Animation model
    animation = utils.create_animation(frames_tuple)

    # return animation
    return animation
