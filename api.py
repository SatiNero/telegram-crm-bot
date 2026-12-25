from fastapi import FastAPI, HTTPException
from src.crud import (
    add_client_db,
    get_all_clients_db,
    get_client_by_id_db,
    update_client_car_db,
    delete_client_db,
    add_order_db,
    get_all_orders_db,
    order_by_id_db,
    order_by_client_id_db,
    update_order_db,
    delete_order_db
)
from src.schemas import User, CarUpdate, OrderCreate, OrderUpdate


app = FastAPI()


@app.get("/")
def read_root() -> dict:
    return{"message": "Hello! This is my API with SQLAlchemy 2.0"}


@app.post("/register")
def register_user(user: User) -> dict:
    add_client_db(name=user.name, car=user.car)

    return{
        "status": "success",
        "user_name": user.name,
        "car": user.car
        }

@app.get("/clients")
def get_clients() -> list[dict]:
    clients = get_all_clients_db()
    return [{"id": client.id, 
             "name": client.name, 
             "car": client.car
             } for client in clients]

@app.get("/clients/{client_id}")
def get_client_by_id(client_id: int) -> dict:
    client = get_client_by_id_db(client_id)

    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    return {"id": client.id, "name": client.name, "car": client.car}

@app.get("/clients/{client_id}/orders")
def order_by_client_id(client_id: int) -> list[dict]:
    client = get_client_by_id_db(client_id)

    if not client:
        raise HTTPException(status_code=404, detail="Client not found")

    client_orders = order_by_client_id_db(client_id)
    return [{
        "id": order.id,
        "product": order.product_name, 
        "price": order.price
        } for order in client_orders]

@app.put("/clients/{client_id}")
def update_car(client_id:int, data: CarUpdate) -> dict:
    success = update_client_car_db(client_id = client_id, new_car = data.car)

    if not success:
        raise HTTPException(status_code=404, detail="Client not found")
    
    return{
        "status": "success", 
        "client_id": client_id,
        "new_car": data.car
        }

@app.delete("/clients/{client_id}")
def delete_client(client_id: int) -> dict:
    success = delete_client_db(client_id)

    if not success:
        raise HTTPException(status_code=404, detail="Client not found")
    return {
        "status": "success", 
        "client_id": client_id
        }


@app.post("/orders")
def add_order(order: OrderCreate) -> dict:
    add_order_db(product_name=order.product_name, price=order.price, client_id=order.client_id)

    return{
        "status": "success",
        "product_name": order.product_name,
        "price": order.price,
        "client_id": order.client_id
    }

@app.get("/orders")
def get_all_orders() -> list[dict]:
    orders = get_all_orders_db()

    return [{
        "id": order.id,
        "product_name": order.product_name, 
        "price": order.price, 
        "client_id": order.client_id,
        "client_name": order.client.name
        } for order in orders]

@app.get("/orders/{order_id}")
def get_order_by_id(order_id: int) -> dict:
    order = order_by_id_db(order_id)

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return {
        "status": "success",
        "id": order.id,
        "product_name": order.product_name,
        "price": order.price,
        "client_id": order.client_id,
        "client_name": order.client.name
            }

@app.put("/orders/{order_id}")
def update_order(order_id: int, date: OrderUpdate) -> dict:
    success = update_order_db(order_id = order_id, new_product_name = date.product_name, new_price = date.price)

    if not success:
        raise HTTPException(status_code=404, detail="Order not found")

    return{
        "status": "success",
        "order_id": order_id,
        "product_name": date.product_name,
        "price": date.price
    }

@app.delete("/orders/{order_id}")
def delete_order(order_id: int) -> dict:
    success = delete_order_db(order_id)

    if not success:
        raise HTTPException(status_code=404, detail="Order not found")
    return {
        "status": "success",
        "order_id": order_id
    }