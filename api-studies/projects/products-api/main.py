from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Products API",
    description="REST API for product and inventory management.",
    version="0.1.0",
)


products = [
    {
        "id": 1,
        "name": "Keyboard",
        "price": 149.90,
        "stock": 20,
        "active": True,
    },
    {
        "id": 2,
        "name": "Mouse",
        "price": 89.90,
        "stock": 5,
        "active": True,
    },
    {
        "id": 3,
        "name": "Headset",
        "price": 249.90,
        "stock": 0,
        "active": False,
    },
]


class ProductCreate(BaseModel):
    name: str
    price: float
    stock: int = 0


class ProductUpdate(BaseModel):
    name: str | None = None
    price: float | None = None
    stock: int | None = None


@app.get(
    "/products",
    tags=["Products"],
    summary="List products",
    description="Retrieve products with optional filters.",
)
def list_products(
    active: bool | None = None,
    max_price: float | None = None,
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
