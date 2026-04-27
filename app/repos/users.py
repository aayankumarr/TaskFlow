from sqlalchemy.orm import Session
from app.models.orm_models import User
from app.schemas.user import UserCreate


class UserRepository:
    def __init__(self,db: Session):
        self.db = db

    def create_user(self,data :UserCreate):
        user = User(
            name =  data.name,
            email = data.email,
        )

        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user
    
    def get_all_users(self) -> list[User]:
        return self.db.query(User).all()

    def get_by_id(self, user_id: int) -> User | None:
        return self.db.query(User).filter(User.id == user_id).first()