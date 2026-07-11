from pydantic import BaseModel


class Calendar(BaseModel):
    id: int
    name: str
    done: bool = False
    priority: str | None = None
