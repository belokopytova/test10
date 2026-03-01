import datetime

import crud
from dependency import SessionDependency
from fastapi import FastAPI, Request
from lifespan import lifespan
from models import Todo
from pydantic import BaseModel
from schema import (
    CreateTodoRequest,
    GetTodoResponse,
    IdResponse,
    SearchTodoResponse,
    UpdateTodoRequest,
)
from sqlalchemy import select

app = FastAPI(
    title="Todo API",
    terms_of_service="",
    description="list of todos",
    lifespan=lifespan,
)


@app.post("/v1/todo", response_model=IdResponse)
async def create_todo(session: SessionDependency, item: CreateTodoRequest):
    todo = Todo(title=item.title, important=item.important)
    await crud.add_item(session, todo)
    return todo.id_dict


@app.get("/v1/todo/{todo_id}", response_model=GetTodoResponse)
async def get_todo(session: SessionDependency, todo_id: int):
    todo = await crud.get_item_by_id(session, Todo, todo_id)
    return todo.dict


@app.get("/v1/todo/", response_model=SearchTodoResponse)
async def search_todo(session: SessionDependency, title: str, important: bool = None):
    query = select(Todo)
    if important is None:
        query = query.where(Todo.title == title)
    else:
        query = query.where(Todo.title == title, Todo.important == important)
    query = query.limit(10000)

    todos = await session.scalars(query)
    return {"todos": [todo.id for todo in todos]}


@app.patch("/v1/todo/{todo_id}", response_model=IdResponse)
async def update_todo(
    session: SessionDependency, todo_id: int, item: UpdateTodoRequest
):
    todo = await crud.get_item_by_id(session, Todo, todo_id)
    if item.title is not None:
        todo.title = item.title
    if item.important is not None:
        todo.important = item.important
    if item.done:
        todo.done = item.done
        todo.end_time = datetime.datetime.now()
    # update_payload = item.model_dump(exclude_unset=True)
    # if update_payload.get("done"):
    #     update_payload["end_time"] = datetime.datetime.now()
    # for key, value in update_payload.items():
    #     setattr(todo, key, value)
    #
    await crud.add_item(session, todo)

    return {"id": todo_id}


@app.delete("/v1/todo/{todo_id}", response_model=IdResponse)
async def delete_todo(session: SessionDependency, todo_id: int):
    todo = await crud.get_item_by_id(session, Todo, todo_id)
    await crud.delete_item(session, todo)
    return {"id": todo_id}
