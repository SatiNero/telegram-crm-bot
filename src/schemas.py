from pydantic import BaseModel

class User(BaseModel):
    name: str
    car: str

class CarUpdate(BaseModel):
    car: str

class OrderCreate(BaseModel):
    product_name: str
    price: int
    client_id: int

class OrderUpdate(BaseModel):
    product_name: str
    price: int