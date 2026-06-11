from pydantic import BaseModel

class Calculator(BaseModel):
    n:float
    m:float

    