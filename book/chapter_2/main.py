from datetime import datetime

from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse

# from pydantic import BaseModel, validator
from pydantic import BaseModel, Field

app = FastAPI()

# CUSTOM VALIDATOR


# class Item(BaseModel):
#     name: str  # Required
#     price: float  # Required
#     description: str = None  # Optional
#     tax: float = 0.0  # Optional with a default value

#     @validator("tax")
#     def validate_tax(cls, v):
#         if v is not None and v < 0:
#             raise ValueError("Tax cannot be negative")
#         return v


# USING FIELD() FOR DEFAULT VALUES AND CONSTRAINTS


class Item(BaseModel):
    name: str = Field(..., min_length=3)  # Required
    price: float = Field(..., ge=0)  # Required with a minimum of 0
    description: str = None  # Optional field
    tax: float = Field(0.0, ge=0)  # Optional with a default value and minimun of 0


# CUSTOMIZING STATUS CODE

# @app.post("/items/", status_code=status.HTTP_201_CREATED)
# async def create_item(item: Item):
#     return {"name": item.name, "price": item.price}


# CUSTOMIZING RESPONSE CONTENT


@app.post("/items/", status_code=status.HTTP_201_CREATED)
async def create_item(item: Item):
    if item.name == "string":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Item's name is empty"
        )

    headers = {"X-Custom-Header": "CacheControl"}
    response_data = {"timestamp": datetime.now().isoformat(), "data": item.name}

    return JSONResponse(content=response_data, headers=headers)
