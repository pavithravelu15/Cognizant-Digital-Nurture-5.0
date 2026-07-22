from fastapi import FastAPI
import jwt

app = FastAPI()
SECRET = "mysecret"

@app.post("/login")
def login():
    token = jwt.encode({"user": "admin"}, SECRET, algorithm="HS256")
    return {"token": token}

@app.get("/profile")
def profile():
    return {"message": "Protected Route"}