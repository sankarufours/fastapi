from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Sample FastAPI App",
    description="A minimal FastAPI application demonstrating Swagger (OpenAPI) UI.",
    version="0.1.0",
)


class Item(BaseModel):
    id: int
    name: str
    price: float


@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Hello World"}


@app.get("/items/{item_id}", response_model=Item, tags=["Items"])
def read_item(item_id: int):
    return Item(id=item_id, name=f"Item {item_id}", price=9.99)


@app.post("/items/", response_model=Item, tags=["Items"])
def create_item(item: Item):
    return item
