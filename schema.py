import re
from pydantic import BaseModel, StrictBool, StrictStr, field_validator


def word_count(text: str) -> int:
    return len(re.split(r"\s+", text.strip()))


class Draft(BaseModel):
    reply: StrictStr
    used_facts: list[StrictStr]
    needs_human: StrictBool

    @field_validator("reply")
    @classmethod
    def check_word_count(cls, text: str) -> str:
        if not (word_count(text) < 120):
            raise ValueError("must be under 120 words")
        return text
