from pydantic import BaseModel, Field, field_validator
from typing import Optional

class CustomerBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)
    email: str = Field(..., min_length=1, max_length=150)
    phone: Optional[str] = Field(None, max_length=50)

    @field_validator("email")
    @classmethod
    def email_must_not_be_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El mail es obligatorio")
        return value

class CustomerCreate(CustomerBase):
    pass

class CustomerResponse(CustomerBase):
    id: int
    
    class Config:
        from_attributes = True