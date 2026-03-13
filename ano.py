from pydantic import BaseModel,Field
from typing import Annotated

class User(BaseModel):
    name:str=Field(...,min_length=8)
    age:int=Field(...,ge=18)


'''Annotated
---------

Annotated is used to attach metadata to a type.

Syntax:
Annotated[type, metadata]

Example:
Annotated[int, Field(gt=18)]

Meaning:
Value must be an integer
with validation rule gt=18.

Used by frameworks like:
Pydantic, FastAPI.'''