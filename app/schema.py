import datetime

from pydantic import BaseModel


class IdResponse(BaseModel):
    id: int


class CreateTodoRequest(BaseModel):
    title: str
    important: bool | None = False


class GetTodoResponse(BaseModel):
    id: int
    title: str
    important: bool
    done: bool
    start_time: datetime.datetime
    end_time: datetime.datetime | None


class SearchTodoResponse(BaseModel):
    todos: list[int]


class UpdateTodoRequest(BaseModel):
    title: str | None = None
    important: bool | None = None
    done: bool | None = None
