from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class InvoiceBase(BaseModel):
    customer_id: int
    amount: float = Field(gt=0)
    description: Optional[str] = Field(default=None, max_length=500)


class InvoiceCreate(InvoiceBase):
    pass


class InvoiceUpdate(BaseModel):
    amount: Optional[float] = Field(default=None, gt=0)
    description: Optional[str] = Field(default=None, max_length=500)


class InvoiceRead(InvoiceBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
