from fastapi import APIRouter

router = APIRouter(
    prefix="/api/users",
    tags=["Users"]
)

@router.get("/")
def get_users():
    return {
        "success": True,
        "message": "Users fetched successfully",
        "data": [
            {
                "id": 1,
                "name": "Lakpa",
                "role": "Developer"
            },
            {
                "id": 2,
                "name": "Ram",
                "role": "Admin"
            }
        ]
    }


@router.get("/{user_id}")
def get_user(user_id: int):
    return {
        "success": True,
        "message": "User fetched successfully",
        "user_id": user_id
    }