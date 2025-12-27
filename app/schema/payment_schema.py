from pydantic import BaseModel
from typing import List

class PaymentCreate(BaseModel):
    amount: float
    currency: str


class PaymentResponse(BaseModel):
    id: int
    amount: float
    currency: str
    status: str

    class Config:
        from_attributes = True


class PaymentListResponse(BaseModel):
    items: List[PaymentResponse]
    limit: int
    offset: int
