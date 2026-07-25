from fastapi import FastAPI
from typing import  Optional
from pydantic import BaseModel
app=FastAPI()

@app.get('/')
def read_root():
    return {"message":"Hello world!"}

@app.get('/greet')
def greet():
    return {"message": "Hello Hemanth!!"}

@app.get('/greet/{name}')
def greet(name:str ,age: Optional[int]=None):
    return {"message":f"Hello {name}! and your age is {age}."}

class student(BaseModel):
    name:str
    age:int
    roll:int
@app.post('/create_student')
def create_student(student:student):
    return {
        "name":student.name,
        "age":student.age,
        "roll":student.roll
    }