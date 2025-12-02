from fastapi import APIRouter

router = APIRouter()

@router.get("/hello")
def say_hello():
    return {
        "message":"HELLO from my website!"
    }


@router.get("/info")
def user_info(name:str,age:int):
    return {
        "name":name,
        "age":age
    }

@router.get("/search")
def search_users(limit:int=10,active:bool=True):
    return {
        "limit":limit,
        "active":active
    }
@router.get("/{user_id}/activity")
def user_activity(user_id:int,limit:int=10):
    return {
        "user_id":user_id,
        "limit":limit,
        "notes":"activity fake data"
    }


@router.get("/{user_id}")
def get_user(user_id:int):
    return{
        "user_id":user_id,
        "status":"active"   
    }


