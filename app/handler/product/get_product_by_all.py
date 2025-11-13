import logging
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.product_schema import ProductListApiResponse, ProductResponse
from app.service.product.product_service import find_all

logger = logging.getLogger(__name__)
router = APIRouter(tags=["PRODUCTS"])

@router.get("/find_all", response_model=ProductListApiResponse, summary="read all products")
def find_all_products(db: Session = Depends(get_db)) -> ProductListApiResponse:
    products = find_all(db)
    
    product_data = [ProductResponse.model_validate(product) for product in products]
    
    return ProductListApiResponse(
        status_code=status.HTTP_200_OK,
        message="Products retrieved successfully",
        data=product_data
    )