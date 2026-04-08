from pydantic import BaseModel, field_validator
import re

class PlayerCreate(BaseModel):
    name: str
    position: str
    number: int

    @field_validator("name", "position")
    def validate_string(cls, value):
        if not re.match("^[A-Za-z ]+$", value):
            raise ValueError("Only letters allowed")
        return value

    @field_validator("number")
    def validate_number(cls, value):
        if value <= 0:
            raise ValueError("Must be positive")
        return value