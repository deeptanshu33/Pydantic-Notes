from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    is_active: bool

data = {'id': 120, 'name': "Raj", 'is_active': "true"}

user = User(**data)

print(user)