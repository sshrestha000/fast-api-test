from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional

class PriceStatus(str,Enum):
    open="open"
    in_progress="in_progress"
    closed="closed"

class CreatePrice(BaseModel):
    commodity:str=Field(min_length=3,max_length=50)
    min_price:int=Field(ge=1, le=9999)
    max_price:int=Field(ge=1, le=9999)
    def model_validator(cls,values):
        if values['max_price']<= values["min_price"]:
            raise ValueError("Max price must  be greater")
        return values
    status:Optional[PriceStatus]=None

class UpdatePrice(BaseModel):
    commodity:Optional[str]=Field(default=None,max_length=50)
    min_price:Optional[int]=Field(ge=1, le=9999)
    max_price:Optional[int]=Field(ge=1, le=9999)
    status:Optional[PriceStatus]=None

class PriceOut(BaseModel):
    id:str
    commodity:str
    min_price:int
    max_price:int
    status:PriceStatus

