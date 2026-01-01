from models import User
from sqlalchemy.orm import Session
from sqlalchemy import select

def create_user(db:Session, name:str):
    new_user = User(name=name)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_users(db:Session):
    stmt = select(User)
    result = db.execute(stmt)
    user = result.scalars().all()
    return user

def get_user_by_id(db:Session, user_id:int):
    stmt = select(User).where(User.id==user_id)
    result = db.execute(stmt)
    user = result.scalar_one_or_none()
    return user

def update_user(db:Session, user_id:int, new_name:str):
    user = get_user_by_id(db, user_id)
    if user:
        user.name = new_name
        db.commit()
        db.refresh(user)
    return user

def delete_user(db:Session, user_id:int):
    user = get_user_by_id(db, user_id)
    if user:
        db.delete(user)
        db.commit()
        return True
    return False

