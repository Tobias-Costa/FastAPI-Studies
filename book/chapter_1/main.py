from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="My first FastAPI app",
    description="It's comprehends all the chapter one content",
    version="1.0.0"
)

# GET

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}

# POST

class Item(BaseModel):
    name: str
    price: float

@app.post("/items/")
def create_item(item: Item):
    return {"name": item.name, "price": item.price}

# PUT

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_id": item_id, "name": item.name, "price": item.price}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    return {"message": f"Item with ID {item_id} has been deleted."}


# Query parameters
@app.get("/items/")
def read_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}

# Combining Path and Query Parameters

@app.get("/item/detail/{item_id}")
def read_item(item_id: int, detail: bool):
    if detail:
        return {"item_id": item_id, "detail": "Full Acess"}
    return {"item_id": item_id}