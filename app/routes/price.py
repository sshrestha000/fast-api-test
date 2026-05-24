import uuid
from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas import CreatePrice, UpdatePrice, PriceOut, PriceStatus
from app.storage import load_data, save_data

router = APIRouter(prefix="/api-test/v1/price", tags=["prices"])

@router.get("/", response_model=List[PriceOut])
async def get_prices():
    prices = load_data()
    return prices

@router.post("/", response_model=PriceOut, status_code=status.HTTP_201_CREATED)
def create_price(payload: CreatePrice):
    prices = load_data()
    new_price = {
        "id": str(uuid.uuid4()),
        "commodity": payload.commodity,
        "min_price": int(payload.min_price),
        "max_price": int(payload.max_price),
        "status": PriceStatus.open
    }
    prices.append(new_price)
    save_data(prices)
    return new_price

@router.get("/{price_id}", response_model=PriceOut)
def get_price(price_id: str):
    prices = load_data()
    for price in prices:
        if price["id"] == price_id:
            return price
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")

@router.put("/{price_id}", response_model=PriceOut)
def update_price(price_id: str, payload: UpdatePrice):
    prices = load_data()
    for index, price in enumerate(prices):
        if price["id"] == price_id:
            updated_price = price.copy()
            if payload.commodity is not None:
                updated_price["commodity"] = payload.commodity
            if payload.min_price is not None:
                updated_price["min_price"] = int(payload.min_price)
            if payload.max_price is not None:
                updated_price["max_price"] = int(payload.max_price)
            if payload.status is not None:
                updated_price["status"] = payload.status
            prices[index] = updated_price
            save_data(prices)
            return updated_price
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found")

@router.delete("/{price_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_price(price_id: str):
    prices = load_data()
    for index, price in enumerate(prices):
        if price["id"] == price_id:
            prices.pop(index)
            save_data(prices)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found")