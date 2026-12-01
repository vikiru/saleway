from sqlalchemy.orm import InstrumentedAttribute, selectinload
from sqlmodel import col, select
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel.sql.expression import SelectOfScalar

from models import Product, ProductImage


def _select_products_with_images() -> SelectOfScalar[Product]:
    # The class attribute is a mapped descriptor, unlike the instance value.
    image: object = Product.image
    if not isinstance(image, InstrumentedAttribute):
        raise TypeError('Product.image is not mapped as a relationship')
    return select(Product).options(selectinload(image))


async def get_all_products_with_images(session: AsyncSession):
    statement = _select_products_with_images().order_by(col(Product.id))
    result = (await session.exec(statement)).all()
    products_data = []
    for product in result:
        product_dict = product.model_dump(exclude_none=True)
        if hasattr(product, 'image') and product.image:
            product_dict['image'] = product.image.model_dump(exclude_none=True)
        products_data.append(product_dict)
    return products_data


async def get_products_by_category(session: AsyncSession, category: str):
    statement = _select_products_with_images().where(Product.category == category).order_by(col(Product.id))
    result = (await session.exec(statement)).all()
    products_data = []
    for product in result:
        product_dict = product.model_dump(exclude_none=True)
        if hasattr(product, 'image') and product.image:
            product_dict['image'] = product.image.model_dump(exclude_none=True)
        products_data.append(product_dict)
    return products_data


async def get_product_by_id(session: AsyncSession, product_id: int):
    statement = _select_products_with_images().where(Product.id == product_id)
    product = (await session.exec(statement)).first()
    if not product:
        return None
    product_dict = product.model_dump(exclude_none=True)
    if hasattr(product, 'image') and product.image:
        product_dict['image'] = product.image.model_dump(exclude_none=True)
    return product_dict


async def get_products_by_brand(session: AsyncSession, brand: str):
    statement = _select_products_with_images().where(Product.brand == brand).order_by(col(Product.id))
    result = (await session.exec(statement)).all()
    products_data = []
    for product in result:
        product_dict = product.model_dump(exclude_none=True)
        if hasattr(product, 'image') and product.image:
            product_dict['image'] = product.image.model_dump(exclude_none=True)
        products_data.append(product_dict)
    return products_data


async def get_product_by_name(session: AsyncSession, name: str):
    statement = _select_products_with_images().where(Product.name == name)
    result = (await session.exec(statement)).all()
    products_data = []
    for product in result:
        product_dict = product.model_dump(exclude_none=True)
        if hasattr(product, 'image') and product.image:
            product_dict['image'] = product.image.model_dump(exclude_none=True)
        products_data.append(product_dict)
    return products_data


async def get_product_images(session: AsyncSession):
    statement = select(ProductImage)
    result = (await session.exec(statement)).all()
    return result


async def get_product_images_by_product_id(session: AsyncSession, product_id: int):
    statement = select(ProductImage).where(ProductImage.product_id == product_id)
    result = (await session.exec(statement)).all()
    return result
