from fastapi import APIRouter
from DB_requests import get_tables, get_item_to_id, post_item, put_item, delete_item
from schemas import ItemDep, ItemPutDep

router = APIRouter(
    prefix="/items",
)


@router.get("/all")
async def get_all_info():
    result = await get_tables()
    return {"status": "Ok", "items": result}

@router.get("/{id}")
async def get_info_to_id(id_item: int):
    result = await get_item_to_id(id_item)
    return {"status": "Ok", "item": result}

@router.post("/")
async def post(item: ItemDep):
    await post_item(item)
    return {"status": "Ok"}

@router.put("/{id}")
async def put(item: ItemPutDep):
    result = await put_item(item)
    return {"status": "Ok", "item_id": result}

@router.delete("/{id}")
async def delete(item_id: int):
    result = await delete_item(item_id)
    return {"status": "Ok", "item_id": result}