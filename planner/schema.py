from pydantic import BaseModel
from typing import Literal

class Task(BaseModel):
    agent: str
    task: str


class Plan(BaseModel):
    tasks: list[Task]