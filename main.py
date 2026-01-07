from model import User
from fastapi import FastAPI

#data
users = [
    User(id = 1, name="Raj",age =12,relation=True,gender="Male")
]
#instance of fastapi
app = FastAPI()
#routes
@app.get("/")
async def homepage():
    return {"message":"Welcome to FastAPI"}

@app.get("/users")
async def user_info():
    return users

#creating new user
@app.post("/users")
async def create_user(user:User):
    users.append(user)
    return {"message":f"new user created successfully {user}"}

@app.get("/users/{id}")
async def specific_user(id:int):
    for user in users:
        if user.id==id:
            return user
    return {"error":f"There is no user with Id-{id}"}
#update
@app.put("/users/{id}")
async def update_user(id:int,user:User):
    for i in range(len(users)):
        if users[i].id==id:
            users[i]=user
        return {"message":f"user data is updated {user}"}
    return {"error":"Failed to update"}
#delete
@app.delete("/users/{id}")
async def delete_user(id:int):
    for i in range(len(users)):
        if users[i].id==id:
            delete_user=users.pop(i)
        return {"message":f"Id-{id} is deleted"}
    return {"error":"No user with Id-{id}"}