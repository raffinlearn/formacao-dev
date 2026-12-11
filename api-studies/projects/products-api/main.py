from decimal import Decimal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

app = FastAPI(
    title="Products API",
    description="REST API for product and inventory management.",
    version="0.2.0",
)


products = [
    {
        "id": 1,
        "name": "Keyboard",
        "price": Decimal("149.90"),
        "stock": 20,
        "active": True,
    },
    {
        "id": 2,
        "name": "Mouse",
        "price": Decimal("89.90"),
        "stock": 5,
        "active": True,
    },
    {
        "id": 3,
        "name": "Headset",
        "price": Decimal("249.90"),
        "stock": 0,
        "active": False,
    },
]


class ProductBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    stock: int = Field(ge=0)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Product name cannot be blank")

        return value


class ProductCreate(ProductBase):
    stock: int = Field(ge=0, default=0)


class ProductUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )

    price: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=10,
        decimal_places=2,
    )

    stock: int | None = Field(
        default=None,
        ge=0,
    )

    @field_validator("name", "price", "stock")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Field cannot be null")

        return value

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        return ProductBase.validate_name(value)


class ProductResponse(ProductBase):
    id: int
    active: bool


@app.get(
    "/products",
    response_model=list[ProductResponse],
    tags=["Products"],
    summary="List products",
    description="Retrieve products with optional filters.",
)
def list_products(
    active: bool | None = None,
    max_price: Decimal | None = None,
    min_stock: int | None = None,
):
    filtered_products = products

    if active is not None:
        filtered_products = [
            product for product in filtered_products if product["active"] == active
        ]

    if max_price is not None:
        filtered_products = [
            product for product in filtered_products if product["price"] <= max_price
        ]

    if min_stock is not None:
        filtered_products = [
            product for product in filtered_products if product["stock"] >= min_stock
        ]

    return filtered_products


@app.get(
    "/products/{product_id}",
    response_model=ProductResponse,
    tags=["Products"],
    summary="Get product by ID",
    description="Retrieve a specific product by its identifier.",
    responses={404: {"description": "Product not found"}},
)
def get_product(product_id: int):
    for product in products:
        if product_id == product["id"]:
            return product

    raise HTTPException(status_code=404, detail="Product not found")


@app.post(
    "/products",
    response_model=ProductResponse,
    status_code=201,
    tags=["Products"],
    summary="Create product",
    description="Create a new product.",
)
def create_product(product: ProductCreate):
    new_id = max((p["id"] for p in products), default=0) + 1
    active = product.stock > 0

    product_dict = {
        "id": new_id,
        "name": product.name,
        "price": product.price,
        "stock": product.stock,
        "active": active,
    }

    products.append(product_dict)

    return product_dict


@app.put(
    "/products/{product_id}",
    response_model=ProductResponse,
    tags=["Products"],
    summary="Replace product",
    description="Replace an existing product.",
    responses={404: {"description": "Product not found"}},
)
def replace_product(product_id: int, product: ProductCreate):
    for stored_product in products:
        if product_id == stored_product["id"]:
            stored_product["name"] = product.name
            stored_product["price"] = product.price
            stored_product["stock"] = product.stock
            stored_product["active"] = product.stock > 0

            return stored_product

    raise HTTPException(status_code=404, detail="Product not found")


@app.patch(
    "/products/{product_id}",
    response_model=ProductResponse,
    tags=["Products"],
    summary="Update product",
    description="Partially update an existing product.",
    responses={404: {"description": "Product not found"}},
)
def update_product(product_id: int, product: ProductUpdate):
    for stored_product in products:
        if product_id == stored_product["id"]:
            update_data = product.model_dump(exclude_unset=True)

            stored_product.update(update_data)
            stored_product["active"] = stored_product["stock"] > 0

            return stored_product

    raise HTTPException(status_code=404, detail="Product not found")


@app.delete(
    "/products/{product_id}",
    status_code=204,
    tags=["Products"],
    summary="Delete product",
    description="Remove an existing product.",
    responses={404: {"description": "Product not found"}},
)
def delete_product(product_id: int):
    for stored_product in products:
        if product_id == stored_product["id"]:
            products.remove(stored_product)
            return

    raise HTTPException(status_code=404, detail="Product not found")
