from fastapi import APIRouter   
from models import Calculator
import services

router=APIRouter()

@router.get("/")
def home():
    return {"Message":"Welcome to the Calculator API"}      

@router.post("/add")
def addition(calc:Calculator):
    return services.add(calc)                

@router.post("/sub")
def subtraction(calc:Calculator):
    return services.sub(calc)

@router.post("/mul")
def multiplication(calc:Calculator):
    return services.mul(calc)

@router.post("/div")
def division(calc:Calculator):
    return services.div(calc)
