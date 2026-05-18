from typing import Annotated
from fastapi import Depends
from pydantic import BaseModel


class DefItem(BaseModel):
    name: str
    description: str | None = None
    price: float
    quantity: int

class ItemSchema(DefItem):
    id: int

class PutItem(ItemSchema):
    id: int
    name: str | None = None
    quantity: int | None = None
    description: str | None = None
    price: float | None = None




ItemDep = Annotated[DefItem, Depends(DefItem)]
ItemPutDep = Annotated[PutItem, Depends(PutItem)]