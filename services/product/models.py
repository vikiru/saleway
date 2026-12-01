from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from pydantic import NaiveDatetime
from sqlmodel import Field, Relationship, SQLModel, func


class ProductImage(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    product_id: int = Field(foreign_key='product.id', unique=True)
    image_url: str
    image_author: str
    alt_text: str
    attribution: str
    created_at: NaiveDatetime = Field(default_factory=datetime.now)
    updated_at: NaiveDatetime | None = Field(
        default=None, nullable=False, sa_column_kwargs={'server_default': func.now(), 'onupdate': func.now()}
    )

    product: Product = Relationship(back_populates='image')


class Product(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str
    brand: str = Field(index=True)
    category: str = Field(index=True)
    summary: str
    description: str
    price: Decimal
    created_at: NaiveDatetime = Field(default_factory=datetime.now)
    updated_at: NaiveDatetime | None = Field(
        default=None, nullable=False, sa_column_kwargs={'server_default': func.now(), 'onupdate': func.now()}
    )

    image: ProductImage = Relationship(back_populates='product', sa_relationship_kwargs={'lazy': 'joined'})
