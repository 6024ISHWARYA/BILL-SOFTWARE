from pydantic import BaseModel
from datetime import date
from typing import List, Optional

class InvoiceLineCreate(BaseModel):
    description: str
    quantity: float
    unit_price: float


class InvoiceCreate(BaseModel):
    client_id: int
    issue_date: date
    due_date: date
    lines: List[InvoiceLineCreate]


class ClientCreate(BaseModel):
    name: str
    email: Optional[str] = None
    address: Optional[str] = None


class ClientOut(BaseModel):
    id: int
    name: str
    email: Optional[str]
    address: Optional[str]
    class Config:
        orm_mode = True


class InvoiceOut(BaseModel):
    id: int
    invoice_number: str
    total: float
    client: ClientOut
    class Config:
        orm_mode = True