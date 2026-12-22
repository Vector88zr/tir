"""
This module validate a .anim file (it's a .json file) with an schema
"""

import json
import jsonschema
from pathlib import Path
from typing import Any

# find module path
FILE_PATH = Path(__file__)
# find schema path
SCHEMA_PATH =  FILE_PATH.parent.parent / "schema" / "animation.schema.json"

# open schema file and convert to dict type in python
with SCHEMA_PATH.open("r") as f:
    # read schema file and convert into dict type
    SCHEMA = json.load(f)

# check schema file with $schema in file
jsonschema.validators.validator_for(SCHEMA).check_schema(SCHEMA)

def animation_validator(data: dict[str, Any]) -> None:
    """
    get a .anim dict and validate it against the schema
    return None if no error is raised
    """

    # validate animation
    jsonschema.validate(instance=data, schema=SCHEMA)
