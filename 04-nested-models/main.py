from pydantic import BaseModel
from typing import Optional, List

class Address(BaseModel):
    id: int
    street: str
    city: str
    postal_code: str

class User(BaseModel):
    id: int
    name: str
    address: Address

class Comment(BaseModel):
    id: int
    content: str
    replies: Optional[List['Comment']] = None

Comment.model_rebuild()

address = Address(
    id=1,
    street="221B Baker Street",
    city='London',
    postal_code='21030'
)

user = User(
    id=1,
    name="Sherlock",
    address=Address
)

comment = Comment(
    id=1,
    content='sherlocked',
    replies=[Comment(id=2, content='first'), Comment(id=3, content='second')]
)