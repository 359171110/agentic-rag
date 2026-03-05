from typing import List, Optional
from pydantic import BaseModel, Field, field_validator

class QueryAnalysis(BaseModel):
    is_clear: bool = Field(
        description="Indicates if the user's question is clear and answerable."
    )
    questions: List[str] = Field(
        description="List of rewritten, self-contained questions."
    )
    clarification_needed: Optional[str] = Field(
        description="Explanation if the question is unclear.",
        default=None
    )

    @field_validator('clarification_needed', mode='before')
    @classmethod
    def empty_string_to_none(cls, v):
        if v == "":
            return None
        return v