from fastapi import FastAPI

from app.routes.user import router as user_router
from app.routes.product import router as product_router
from app.routes.system import router as system_router
app = FastAPI()

app.include_router(user_router,prefix="/user",tags=["User"])
app.include_router(product_router,prefix="/product",tags = ["Product"])
app.include_router(system_router,prefix="/system",tags = ["System"])
@app.get("/")
def root():
    return {
        "message":"Server running!"
    }