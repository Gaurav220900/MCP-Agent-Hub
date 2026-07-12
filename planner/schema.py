from pydantic import BaseModel
from typing import Literal

class Task(BaseModel):
    agent: Literal["hr", "travel", "finance"]
    task: str


class Plan(BaseModel):
    tasks: list[Task]