from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserResponse
from app.repos.users import UserRepository
from app.database import DatabaseManager


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


def get_db():
    yield from DatabaseManager().get_session()


def get_user_repo(db: Session = Depends(get_db)) -> UserRepository:
    return UserRepository(db)


def get_db():
    yield from DatabaseManager().get_session()

def get_user_repo(db: Session =Depends(get_db)):
    return UserRepository(db)

@router.post("/", response_model=UserResponse, status_code=201)
def create_user(
    data: UserCreate,
    repo: UserRepository = Depends(get_user_repo),
):
    return repo.create_user(data)


@router.get("/", response_model=list[UserResponse])
def get_all_users(
    repo: UserRepository = Depends(get_user_repo),
):
    return repo.get_all_users()


@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(
    user_id: int,
    repo: UserRepository = Depends(get_user_repo),
):
    user = repo.get_by_id(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

