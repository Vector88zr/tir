"""
this file test animation_validator.py
"""

import pytest
import jsonschema

from tir.validators.animation_validator import animation_validator

def test_valid_data():
    """ test animation_validator.animation_validator with valid data """

    # assign valid data
    data = {
        "head": {
            "format_version": "1.0",
            "name": "Test Animation",
            "fps": 30,
            "loop": True
        },
        "frames": [
            {
                "segments": [
                    {
                        "content": "Hello"
                    }
                ]
            }
        ]
    }

    assert animation_validator(data=data) is None

def test_invalid_data():

    # invalid fps (is zero)
    invalid_data = {
        "head": {
            "format_version": "1.0",
            "name": "Test Animation",
            "fps": 0,
            "loop": True
        },
        "frames": [
            {
                "segments": [
                    {
                        "content": "Hello"
                    }
                ]
            }
        ]
    }

    with pytest.raises(jsonschema.ValidationError):
        animation_validator(data=invalid_data)

def test_noheader_data():

    # invalid data without head
    nohead_data = {
        "frames": [
            {
                "segments": [
                    {
                        "content": "Hello"
                    }
                ]
            }
        ]
    }

    with pytest.raises(jsonschema.ValidationError):
        animation_validator(data=nohead_data)

def test_nobody_data():

    # invalid data without body
    nobody_data = {
        "head": {
            "format_version": "1.0",
            "name": "Test Animation",
            "fps": 10,
            "loop": True
        }
    }

    with pytest.raises(jsonschema.ValidationError):
        animation_validator(data=nobody_data)

def test_emptyframes_data():

    # invlaid data with empty frames
    emptyframes_data = {
        "head": {
            "format_version": "1.0",
            "name": "Test Animation",
            "fps": 30,
            "loop": True
        },
        "frames": []
    }

    with pytest.raises(jsonschema.ValidationError):
        animation_validator(data=emptyframes_data)
