import jwt
import datetime

from config.database import db
from models.user_model import User
from werkzeug.security import check_password_hash,generate_password_hash
SECRET_KEY = "mysecretkey"

def signup_service(data):

    username = data.get("username")
    password = data.get("password")

    existing_user = User.query.filter_by(
        username=username
    ).first()

    if existing_user:
        return {"message": "User already exists"}, 400
    hashed_password = generate_password_hash(password)

    new_user = User(
        username=username,
        password=password
    )

    db.session.add(new_user)
    db.session.commit()

    return {"message": "Signup successful"}, 201


def login_service(data):

    username = data.get("username")
    password = data.get("password")

    user = User.query.filter_by(
        username=username,
        password=password
    ).first()

    if not user:
        return {"message": "Invalid credentials"}, 401
    if not check_password_hash(user.password,password):
        return {'message':'Invalid Password'},401

    token = jwt.encode(
        {
            "user_id": user.id,
            "username": username,
            "exp": datetime.datetime.utcnow + datetime.timedelta(hours=1)
        },
        SECRET_KEY,
        algorithm="HS256"
    )

    return {
        "message": "Login successful",
        "token": token
    }, 200