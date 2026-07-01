from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]


class CreatProduct(BaseModel):
    id: int
    name: str = Field(...)
    price: float = Field(..., gt=0)


@app.post("/products")
def add_product(new_product: CreatProduct):
    products.append(new_product.model_dump())
    return products


@app.get("/products")
def show_product():
    return {
        "message": "Toàn bộ danh sách",
        "data": products
    }


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {
                "message": "Đã xóa thành công"
            }
    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )
