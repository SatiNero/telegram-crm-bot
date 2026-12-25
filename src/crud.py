from sqlalchemy import select
from src.database import SessionLocal
from src.models import Client, Order
from sqlalchemy.orm import selectinload

def add_client_db(name: str, car: str) -> None:
    with SessionLocal() as session:
        session.add(Client(name=name, car=car))
        session.commit()

def get_all_clients_db() -> list:
    with SessionLocal() as session:
        clients = session.scalars(select(Client)).all()
        return clients

def get_client_by_id_db(client_id: int) -> Client | None:
    with SessionLocal() as session:
        return session.scalars(select(Client).where(Client.id == client_id)).one_or_none()

def update_client_car_db(client_id: int, new_car: str) -> bool:
    with SessionLocal() as session:
        client = session.scalars(select(Client).where(Client.id == client_id)).one_or_none()
        if client:
            client.car = new_car
            session.commit()
            return True
        return False

def delete_client_db(client_id: int) -> bool:
    with SessionLocal() as session:
        client = session.scalars(select(Client).where(Client.id == client_id)).one_or_none()
        if client:
            session.delete(client)
            session.commit()
            return True
        return False


def add_order_db(product_name: str, price: int, client_id: int) -> None:
    with SessionLocal() as session:
        session.add(Order(product_name=product_name, price=price, client_id=client_id))
        session.commit()

def get_all_orders_db() -> list:
    with SessionLocal() as session:
        orders = session.scalars(select(Order).options(selectinload(Order.client))).all()
        return orders

def order_by_id_db(order_id: int) -> list:
    with SessionLocal() as session:
        return session.scalars(select(Order).where(Order.id == order_id).options(selectinload(Order.client))).one_or_none()

def order_by_client_id_db(client_id: int) -> list:
    with SessionLocal() as session:
        orders = session.scalars(select(Order).where(Order.client_id == client_id)).all()
        return orders

def update_order_db(order_id, new_product_name, new_price) -> bool:
    with SessionLocal() as session:
        order = session.scalars(select(Order).where(Order.id == order_id)).one_or_none()
        if order:
            order.product_name = new_product_name
            order.price = new_price
            session.commit()
            return True
        return False

def delete_order_db(order_id) -> bool:
    with SessionLocal() as session:
        order = session.scalars(select(Order).where(Order.id == order_id)).one_or_none()
        if order:
            session.delete(order)
            session.commit()
            return True
        return False