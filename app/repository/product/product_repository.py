from typing import List, Optional 

from sqlalchemy.orm import Session
from sqlalchemy import select, insert, update

from app.models.product import Product
from app.schemas.product_schema import ProductCreate


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db 

    def get_by_id(self, product_id: int) -> Optional[Product]:
        stmt = select(Product).where(Product.id == product_id)
        return self.db.execute(stmt).scalars().first()

    def get_by_name(self, product_name: str) -> Optional[Product]:
        stmt = select(Product).where(Product.name == product_name)
        return self.db.execute(stmt).scalars().first()

    def get_all(self) -> List[Product]:
        stmt = select(Product)
        return list(self.db.execute(stmt).scalars().all())