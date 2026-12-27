# For this chapter, those requirements below is requisited:
# fastapi[all], sqlalchemy, psycopg2
# It's already in requirements.txt file

from fastapi import HTTPException
from models import Base, User
from sqlalchemy import create_engine
from sqlalchemy.exc import IntegrityError, OperationalError
from sqlalchemy.orm import Session, sessionmaker

# SETTING UP SQLITE DATABASE

# SQLALCHEMY_DATABASE_URL = (
#     "sqlite:///./test.db"  # test.db is the name of the database file and its location
# )

# engine = create_engine(
#     SQLALCHEMY_DATABASE_URL, connect_args={"checl_same_thread": False}
# )


# SETTING UP POSTGRESQL DATABASE

# test.db is the name of the database file and its location
SQLALCHEMY_DATABASE_URL = "postgresql+psycopg2://user:password@localhost/mydatabasename"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

Base.metadata.create_all(bind=engine)  # Create tables in the database

SessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=engine
)  # Session to make queries


# Dependency to get the database session.
# Ensures that a new session is created for each request and closed after the request completes.


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE OPERATION
def create_user(db: Session, username: str, email: str):
    try:
        db_user = User(username=username, email=email)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except IntegrityError:  # Database constraints violated
        db.rollback()
        raise HTTPException(
            status_code=400, detail="User with this username or email already exists"
        )


# READ OPERATION
def get_user_by_username(db: Session, username: str):
    try:
        user = db.query(User).filter(User.username == username).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    except OperationalError:  # System error
        raise HTTPException(status_code=500, detail="Database connection error")


# UPDATE OPERATION
def update_user_email(db: Session, user_id: int, new_email: str):
    if not new_email:
        raise HTTPException(status_code=400, detail="New email cannot be empty")

    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    try:
        db_user.email = new_email
        db.commit()
        db.refresh(db_user)
        return db_user
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400, detail="User with this email already exists"
        )


# DELETE OPERATION
def delete_user(db: Session, user_id: int):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    try:
        db.delete(db_user)
        db.commit()
        return db_user
    except OperationalError:
        db.rollback()
        raise HTTPException(
            status_code=500, detail="Database error while deleting user"
        )
