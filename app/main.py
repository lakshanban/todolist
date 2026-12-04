from fastapi import FastAPI, HTTPException
from app.schemas.todo import TodoCreate, TodoUpdate, TodoResponse

app = FastAPI(
  title="Todo List Fast API project",
  description="My first fast api project",
  version="1.0.0"
)

# In-memory storage
todos: dict[int, TodoResponse] = {}
next_id: int = 1

#create Todo
@app.post("/todos", response_model=TodoResponse, status_code=201)
async def create_todo(todo: TodoCreate) -> TodoResponse:
  global next_id

  new_todo = TodoResponse(
    id=next_id,
    title=todo.title,
    description=todo.description,
    completed=False
  )

  todos[next_id] = new_todo
  next_id = next_id + 1

  return new_todo

#get all Todos
@app.get("/todos", response_model=list[TodoResponse])
async def get_todos() -> list[TodoResponse]:
  return list(todos.values())


#get todo by ID
@app.get("/todos/{todo_id}", response_model=TodoResponse)
async def get_todo_by_id(todo_id: int) -> TodoResponse:
  todo = todos.get(todo_id)

  if todo is None:
    raise HTTPException(
      status_code=404,
      detail="Todo not found"
    )

  return todo

#update todo
@app.put("/todos/{todo_id}", response_model=TodoResponse)
async def update_todo(
  todo_id: int,
  updated_todo: TodoUpdate
) -> TodoResponse:

  if todo_id not in todos:
    raise HTTPException(
      status_code=404,
      detail="Todo not found"
    )

  todo = TodoResponse(
    id=todo_id,
    title=updated_todo.title,
    description=updated_todo.description,
    completed=updated_todo.completed
  )

  todos[todo_id] = todo

  return todo

#delete todo
@app.delete("/todos/{todo_id}")
async def delete_todo(todo_id: int) -> dict[str, str]:

  if todo_id not in todos:
    raise HTTPException(
      status_code=404,
      detail="Todo not found"
    )

  del todos[todo_id]

  return {"message": "Todo deleted successfully"}

@app.get("/")
async def root():
  return {
    "message": "Welcome to TodoList api",
    "status": 200,
  }

@app.get("/health")
async def health():
  return {
    "status": "healthy"
  }

