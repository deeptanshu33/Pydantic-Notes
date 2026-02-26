# TODO: Create course model
# each course has modules
# each module has lessons

from pydantic import BaseModel
from typing import List

class Lesson(BaseModel):
    id: int
    name: str

class Module(BaseModel):
    id: int
    name: str
    lessons: List[Lesson]

class Course(BaseModel):
    id: int
    name: str
    modules: List[Module]
