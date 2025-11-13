import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.product_schema import ProductApiResponse, ProductResponse
from app.service.product.product_service import find_name

logger = logging.getLogger(__name__)
router = APIRouter(tags=["PRODUCTS"])

@router.get("/find_name/{product_name}", response_model=ProductApiResponse, summary="read by name")
def find_name_product(product_name: str, db: Session = Depends(get_db)) -> ProductApiResponse:
    product = find_name(db, product_name)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    product_data = ProductResponse.model_validate(product)
    
    return ProductApiResponse(
        status_code=status.HTTP_200_OK,
        message="Product retrieved successfully",
        data=product_data
    )