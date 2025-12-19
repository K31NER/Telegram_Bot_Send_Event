from typing import Literal
from pydantic import BaseModel, field_validator

class InputEvent(BaseModel):
    chat_id: int
    title: str
    message: str
    level: Literal["INFO","ALERTA","ERROR","EXITO"] = "INFO"

    @field_validator("title")
    def validate_title(cls, v):
        return v.title()