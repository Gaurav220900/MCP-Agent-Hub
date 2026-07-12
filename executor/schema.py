from pydantic import BaseModel


class ExecutionResult(BaseModel):
    agent: str
    task: str
    response: str


class ExecutionResults(BaseModel):
    results: list[ExecutionResult]