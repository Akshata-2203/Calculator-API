from models import Calculator

def add(calc:Calculator):
    return {"Message":f"Addition of {calc.n} and {calc.m} is {calc.n + calc.m}"}

def sub(calc:Calculator):
    return {"Message":f"Subtraction of {calc.n} and {calc.m} is {calc.n - calc.m}"}

def mul(calc:Calculator):
    return {"Message":f"Product of {calc.n} and {calc.m} is {calc.n * calc.m}"}

def div(calc:Calculator):
    if calc.m ==0:
        return {"Message":"Error: Division by zero cannot be done"}
    return {"Message":f"Division of {calc.n} and {calc.m} is {calc.n - calc.m}"}

