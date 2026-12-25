""" test animation loader in src/tir/loader/ """

import pytest

from pathlib import Path
from tir.models.animation import Animation
from tir.loader.animation_loader import load_animation
import jsonschema

def test_load_valid_animation():

    # animation path
    animation_path = Path(__file__).parent.parent/"fixtures"/"valid-animation.anim"

    animation = load_animation(animation_path)


    # type of result is Animation
    assert isinstance(animation, Animation)

    # len of frames of result is 2
    assert len(animation.frames) == 2

    # len of first text_segment of first frame is 2
    assert len(animation.frames[0].text_segments) == 2

    # content of first text_segment of first frame is "Hello "
    assert animation.frames[0].text_segments[0].content == "Hello "

    # content of first text_segment of second frame is "World!"
    assert animation.frames[0].text_segments[1].content == "World!"

    # foreground of first text_segment of first frame is "bright_green"
    assert animation.frames[0].text_segments[0].foreground == "bright_green"

    # background of first text_segment of first frame is None
    assert animation.frames[0].text_segments[0].background == None

    # duration of first frame is 500 and int
    assert animation.frames[0].duration == 500

def test_with_wrong_path():

    path = "Wrong Path!"

    with pytest.raises(FileNotFoundError):
        load_animation(path=path)


def test_invalid_anim_file():

    path = Path(__file__).parent.parent/"fixtures"/"invalid-animation.anim"

    with pytest.raises(jsonschema.ValidationError):
        load_animation(path=path)
