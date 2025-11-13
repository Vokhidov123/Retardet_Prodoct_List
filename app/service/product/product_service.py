from typing import Optional, List
from sqlalchemy.orm import Session

from app.repository.product.product_repository import ProductRepository
from app.schemas.product_schema import ProductCreate
from app.models.product import Product

class ProductService:
    def __init__(self, db: Session):
        self.product_repo = ProductRepository(db)

    def get_product_all(self) -> List[Product]:
        return self.product_repo.get_all()

    def get_product_by_name(self, product_name: str) -> Optional[Product]:
        return self.product_repo.get_by_name(product_name)

    def get_product_by_id(self, product_id: int) -> Optional[Product]:
        return self.product_repo.get_by_id(product_id)


def find_all(db: Session) -> List[Product]:
    service = ProductService(db)
    return service.get_product_all()

def find_name(db: Session, product_name: str) -> Optional[Product]:
    service = ProductService(db)
    return service.get_product_by_name(product_name)

def find_id(db: Session, product_id: int) -> Optional[Product]:
    service = ProductService(db)
    return service.get_product_by_id(product_id)