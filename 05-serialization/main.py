from pydantic import BaseModel, ConfigDict
from typing import List
from datetime import datetime

class Address(BaseModel):
    id: int
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    created_at: datetime
    address: Address 

    model_config = ConfigDict(
        json_encoders={
            datetime: lambda v: v.strftime('%d-%m-%Y %H:%M:%S ')
        }
    )

user = User(
    id=1,
    name='Adam',
    email="adam@a.com",
    created_at=datetime(2025, 12, 12, 14, 24, 34),
    address=Address(
        id=1,
        street='Dozen street',
        city='Nagpur',
        zip_code='123390'
    )
)

# model_dump() -> dict
model_dict = user.model_dump()
print(model_dict)
print('=============================\n')
model_json = user.model_dump_json()
print(model_json)