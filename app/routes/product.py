from fastapi import APIRouter

router = APIRouter()

@router.get("/list")
def list_products():
    return {
        "products":[
            "apple",
            "banana",
            "mango"
        ]
    }

@router.get("/details/{pid}")
def product_details(pid:int):
    return {
        "product_id":pid,
        "info":"Sample Product Details"
    }