from fastapi import FastAPI, Depends
from app.database.session import Base, engine, get_db
from sqlalchemy.orm import Session
from app.schema.user import CreateUser, UserResponse
from app.model.user import User

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "fastapi connected successfully!"
    }
    
@app.post("/user", response_model=UserResponse)
def create_user(user_form: CreateUser, db: Session = Depends(get_db)):
    new_user = User(
        name = user_form.name,
        email = user_form.email
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user