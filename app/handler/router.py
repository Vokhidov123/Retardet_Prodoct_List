from fastapi import APIRouter

from app.handler.ping.ping import router as ping_router
from app.handler.product.get_product_by_all import router as find_all_router
from app.handler.product.get_product_by_id import router as find_id_router
from app.handler.product.get_product_by_name import router as find_name_router



api_router = APIRouter()
api_router.include_router(ping_router)
api_router.include_router(find_all_router)
api_router.include_router(find_id_router)
api_router.include_router(find_name_router)
