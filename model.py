from pydantic import BaseModel
from typing import Optional
class User(BaseModel):
    id:int
    name:str
    age:int
    relation: Optional [bool] = False
    gender:str

