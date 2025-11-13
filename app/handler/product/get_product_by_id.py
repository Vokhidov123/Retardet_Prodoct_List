import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.product_schema import ProductApiResponse, ProductResponse
from app.service.product.product_service import find_id

logger = logging.getLogger(__name__)
router = APIRouter(tags=["PRODUCTS"])

@router.get("/find_id/{product_id}", response_model=ProductApiResponse, summary="read by id")
def find_id_product(product_id: int, db: Session = Depends(get_db)) -> ProductApiResponse:
    product = find_id(db, product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    # Конвертируем SQLAlchemy модель в Pydantic модель
    product_data = ProductResponse.model_validate(product)
    
    return ProductApiResponse(
        status_code=status.HTTP_200_OK,
        message="Product retrieved successfully",
        data=product_data
    )