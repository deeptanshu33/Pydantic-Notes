## create employee model
# fields:
# - id: int
# - name: str (min 3 chars)
# - department: optional str default general
# - salary: float (>=10000)

from pydantic import BaseModel, Field
from typing import Optional
class Employee(BaseModel):
    id: int
    name: str = Field(..., min_length=3)
    department: Optional[str] = 'General'
    salary: float = Field(..., ge=10000)

