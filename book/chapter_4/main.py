from database import (
    create_user,
    delete_user,
    get_db,
    get_user_by_username,
    update_user_email,
)
from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

app = FastAPI(title="Database Test", version="1.0")


@app.post("/users/")
def create_user_endpoint(username: str, email: str, db: Session = Depends(get_db)):
    return create_user(db=db, username=username, email=email)


@app.get("/users/{username}")
def read_user(username: str, db: Session = Depends(get_db)):
    user = get_user_by_username(db=db, username=username)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return user


@app.put("/users/{user_id}")
def update_user(user_id: int, new_email: str, db: Session = Depends(get_db)):
    user = update_user_email(db=db, user_id=user_id, new_email=new_email)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return user


@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = delete_user(user_id=user_id, db=db)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return {"detail": "User deleted sucessfully"}
