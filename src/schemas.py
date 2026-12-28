from pydantic import BaseModel, Field

class User(BaseModel):
    name: str = Field(min_length = 1, max_lenght = 50)
    car: str = Field(min_length = 1, max_lenght = 50)

class CarUpdate(BaseModel):
    car: str = Field(min_lenght = 1, max_lenght = 50)

class OrderCreate(BaseModel):
    product_name: str = Field(min_lenght = 1, max_lenght = 100)
    price: int = Field(ge = 0)
    client_id: int = Field(ge = 1)

class OrderUpdate(BaseModel):
    product_name: str = Field(min_lenght = 1, max_lenght = 100)
    price: int = Field(ge = 0)