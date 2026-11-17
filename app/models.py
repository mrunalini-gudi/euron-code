from pydantic import BaseModel, Field


class Operand(BaseModel):
    a: float = Field(description="First number")
    b: float = Field(description="Second number")


class Expression(BaseModel):
    expression: str = Field(description="Math expression, e.g. '2 + 3 * 4'")


class Result(BaseModel):
    result: float


class HistoryEntry(BaseModel):
    expression: str
    result: float
