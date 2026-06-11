from fastapi import APIRouter   
from models import Calculator
from services import service

router=APIRouter()

@router.get("/")
def home():
    return {"Message":"Welcome to the Calculator API"}      

@router.post("/add")
def addition(calc:Calculator):
    return service.add(calc)                

@router.post("/sub")
def subtraction(calc:Calculator):
    return service.sub(calc)

@router.post("/mul")
def multiplication(calc:Calculator):
    return service.mul(calc)

@router.post("/div")
def division(calc:Calculator):
    return service.div(calc)
