from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )
    res = {
        "users_all": users_all,
    }
    return res


async def get_restaurants(db: Session):

    query = db.query(models.Restaurants)

    restaurants_all = query.all()
    restaurants_all = (
        [new_data.to_dict() for new_data in restaurants_all]
        if restaurants_all
        else restaurants_all
    )
    res = {
        "restaurants_all": restaurants_all,
    }
    return res


async def get_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "users_one": users_one,
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details
    role: str = raw_data.role

    record_to_be_added = {
        "name": name,
        "role": role,
        "contact_details": contact_details,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "users_inserted_record": users_inserted_record,
    }
    return res


async def put_users_user_id(db: Session, raw_data: schemas.PutUsersUserId):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details
    role: str = raw_data.role

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "name": name,
            "role": role,
            "user_id": user_id,
            "contact_details": contact_details,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )
    res = {
        "users_edited_record": users_edited_record,
    }
    return res


async def delete_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete
    res = {
        "users_deleted": users_deleted,
    }
    return res


async def get_menu_items(db: Session):

    query = db.query(models.MenuItems)

    menu_items_all = query.all()
    menu_items_all = (
        [new_data.to_dict() for new_data in menu_items_all]
        if menu_items_all
        else menu_items_all
    )
    res = {
        "menu_items_all": menu_items_all,
    }
    return res


async def get_restaurants_restaurant_id(db: Session, restaurant_id: int):

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.restaurant_id == restaurant_id))

    restaurants_one = query.first()

    restaurants_one = (
        (
            restaurants_one.to_dict()
            if hasattr(restaurants_one, "to_dict")
            else vars(restaurants_one)
        )
        if restaurants_one
        else restaurants_one
    )

    res = {
        "restaurants_one": restaurants_one,
    }
    return res


async def post_restaurants(db: Session, raw_data: schemas.PostRestaurants):
    name: str = raw_data.name
    address: str = raw_data.address
    contact_info: str = raw_data.contact_info

    record_to_be_added = {
        "name": name,
        "address": address,
        "contact_info": contact_info,
    }
    new_restaurants = models.Restaurants(**record_to_be_added)
    db.add(new_restaurants)
    db.commit()
    db.refresh(new_restaurants)
    restaurants_inserted_record = new_restaurants.to_dict()

    res = {
        "restaurants_inserted_record": restaurants_inserted_record,
    }
    return res


async def put_restaurants_restaurant_id(
    db: Session, raw_data: schemas.PutRestaurantsRestaurantId
):
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    address: str = raw_data.address
    contact_info: str = raw_data.contact_info

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.restaurant_id == restaurant_id))
    restaurants_edited_record = query.first()

    if restaurants_edited_record:
        for key, value in {
            "name": name,
            "address": address,
            "contact_info": contact_info,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(restaurants_edited_record, key, value)

        db.commit()
        db.refresh(restaurants_edited_record)

        restaurants_edited_record = (
            restaurants_edited_record.to_dict()
            if hasattr(restaurants_edited_record, "to_dict")
            else vars(restaurants_edited_record)
        )
    res = {
        "restaurants_edited_record": restaurants_edited_record,
    }
    return res


async def delete_restaurants_restaurant_id(db: Session, restaurant_id: int):

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.restaurant_id == restaurant_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        restaurants_deleted = record_to_delete.to_dict()
    else:
        restaurants_deleted = record_to_delete
    res = {
        "restaurants_deleted": restaurants_deleted,
    }
    return res


async def get_orders(db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )
    res = {
        "orders_all": orders_all,
    }
    return res


async def get_menu_items_menu_item_id(db: Session, menu_item_id: int):

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.menu_item_id == menu_item_id))

    menu_items_one = query.first()

    menu_items_one = (
        (
            menu_items_one.to_dict()
            if hasattr(menu_items_one, "to_dict")
            else vars(menu_items_one)
        )
        if menu_items_one
        else menu_items_one
    )

    res = {
        "menu_items_one": menu_items_one,
    }
    return res


async def post_menu_items(db: Session, raw_data: schemas.PostMenuItems):
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    description: str = raw_data.description
    price: str = raw_data.price

    record_to_be_added = {
        "name": name,
        "price": price,
        "description": description,
        "restaurant_id": restaurant_id,
    }
    new_menu_items = models.MenuItems(**record_to_be_added)
    db.add(new_menu_items)
    db.commit()
    db.refresh(new_menu_items)
    menu_items_inserted_record = new_menu_items.to_dict()

    res = {
        "menu_items_inserted_record": menu_items_inserted_record,
    }
    return res


async def put_menu_items_menu_item_id(
    db: Session, raw_data: schemas.PutMenuItemsMenuItemId
):
    menu_item_id: int = raw_data.menu_item_id
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    description: str = raw_data.description
    price: str = raw_data.price

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.menu_item_id == menu_item_id))
    menu_items_edited_record = query.first()

    if menu_items_edited_record:
        for key, value in {
            "name": name,
            "price": price,
            "description": description,
            "menu_item_id": menu_item_id,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(menu_items_edited_record, key, value)

        db.commit()
        db.refresh(menu_items_edited_record)

        menu_items_edited_record = (
            menu_items_edited_record.to_dict()
            if hasattr(menu_items_edited_record, "to_dict")
            else vars(menu_items_edited_record)
        )
    res = {
        "menu_items_edited_record": menu_items_edited_record,
    }
    return res


async def delete_menu_items_menu_item_id(db: Session, menu_item_id: int):

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.menu_item_id == menu_item_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        menu_items_deleted = record_to_delete.to_dict()
    else:
        menu_items_deleted = record_to_delete
    res = {
        "menu_items_deleted": menu_items_deleted,
    }
    return res


async def get_order_items(db: Session):

    query = db.query(models.OrderItems)

    order_items_all = query.all()
    order_items_all = (
        [new_data.to_dict() for new_data in order_items_all]
        if order_items_all
        else order_items_all
    )
    res = {
        "order_items_all": order_items_all,
    }
    return res


async def get_orders_order_id(db: Session, order_id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.order_id == order_id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "orders_one": orders_one,
    }
    return res


async def post_orders(db: Session, raw_data: schemas.PostOrders):
    customer_id: int = raw_data.customer_id
    restaurant_id: int = raw_data.restaurant_id
    total_cost: str = raw_data.total_cost
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "total_cost": total_cost,
        "customer_id": customer_id,
        "restaurant_id": restaurant_id,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "orders_inserted_record": orders_inserted_record,
    }
    return res


async def put_orders_order_id(db: Session, raw_data: schemas.PutOrdersOrderId):
    order_id: int = raw_data.order_id
    customer_id: int = raw_data.customer_id
    restaurant_id: int = raw_data.restaurant_id
    total_cost: str = raw_data.total_cost
    status: str = raw_data.status

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.order_id == order_id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "status": status,
            "order_id": order_id,
            "total_cost": total_cost,
            "customer_id": customer_id,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()
        db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )
    res = {
        "orders_edited_record": orders_edited_record,
    }
    return res


async def delete_orders_order_id(db: Session, order_id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.order_id == order_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete
    res = {
        "orders_deleted": orders_deleted,
    }
    return res


async def get_deliveries(db: Session):

    query = db.query(models.Deliveries)

    deliveries_all = query.all()
    deliveries_all = (
        [new_data.to_dict() for new_data in deliveries_all]
        if deliveries_all
        else deliveries_all
    )
    res = {
        "deliveries_all": deliveries_all,
    }
    return res


async def get_order_items_order_item_id(db: Session, order_item_id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.order_item_id == order_item_id))

    order_items_one = query.first()

    order_items_one = (
        (
            order_items_one.to_dict()
            if hasattr(order_items_one, "to_dict")
            else vars(order_items_one)
        )
        if order_items_one
        else order_items_one
    )

    res = {
        "order_items_one": order_items_one,
    }
    return res


async def post_order_items(db: Session, raw_data: schemas.PostOrderItems):
    order_id: int = raw_data.order_id
    menu_item_id: int = raw_data.menu_item_id
    quantity: int = raw_data.quantity
    price_at_purchase: str = raw_data.price_at_purchase

    record_to_be_added = {
        "order_id": order_id,
        "quantity": quantity,
        "menu_item_id": menu_item_id,
        "price_at_purchase": price_at_purchase,
    }
    new_order_items = models.OrderItems(**record_to_be_added)
    db.add(new_order_items)
    db.commit()
    db.refresh(new_order_items)
    order_items_inserted_record = new_order_items.to_dict()

    res = {
        "order_items_inserted_record": order_items_inserted_record,
    }
    return res


async def put_order_items_order_item_id(
    db: Session, raw_data: schemas.PutOrderItemsOrderItemId
):
    order_item_id: int = raw_data.order_item_id
    order_id: int = raw_data.order_id
    menu_item_id: int = raw_data.menu_item_id
    quantity: int = raw_data.quantity
    price_at_purchase: str = raw_data.price_at_purchase

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.order_item_id == order_item_id))
    order_items_edited_record = query.first()

    if order_items_edited_record:
        for key, value in {
            "order_id": order_id,
            "quantity": quantity,
            "menu_item_id": menu_item_id,
            "order_item_id": order_item_id,
            "price_at_purchase": price_at_purchase,
        }.items():
            setattr(order_items_edited_record, key, value)

        db.commit()
        db.refresh(order_items_edited_record)

        order_items_edited_record = (
            order_items_edited_record.to_dict()
            if hasattr(order_items_edited_record, "to_dict")
            else vars(order_items_edited_record)
        )
    res = {
        "order_items_edited_record": order_items_edited_record,
    }
    return res


async def delete_order_items_order_item_id(db: Session, order_item_id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.order_item_id == order_item_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        order_items_deleted = record_to_delete.to_dict()
    else:
        order_items_deleted = record_to_delete
    res = {
        "order_items_deleted": order_items_deleted,
    }
    return res


async def get_deliveries_delivery_id(db: Session, delivery_id: int):

    query = db.query(models.Deliveries)
    query = query.filter(and_(models.Deliveries.delivery_id == delivery_id))

    deliveries_one = query.first()

    deliveries_one = (
        (
            deliveries_one.to_dict()
            if hasattr(deliveries_one, "to_dict")
            else vars(deliveries_one)
        )
        if deliveries_one
        else deliveries_one
    )

    res = {
        "deliveries_one": deliveries_one,
    }
    return res


async def post_deliveries(db: Session, raw_data: schemas.PostDeliveries):
    order_id: int = raw_data.order_id
    driver_id: int = raw_data.driver_id
    delivery_address: str = raw_data.delivery_address
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "order_id": order_id,
        "driver_id": driver_id,
        "delivery_address": delivery_address,
    }
    new_deliveries = models.Deliveries(**record_to_be_added)
    db.add(new_deliveries)
    db.commit()
    db.refresh(new_deliveries)
    deliveries_inserted_record = new_deliveries.to_dict()

    res = {
        "deliveries_inserted_record": deliveries_inserted_record,
    }
    return res


async def put_deliveries_delivery_id(
    db: Session, raw_data: schemas.PutDeliveriesDeliveryId
):
    delivery_id: int = raw_data.delivery_id
    order_id: int = raw_data.order_id
    driver_id: int = raw_data.driver_id
    delivery_address: str = raw_data.delivery_address
    status: str = raw_data.status

    query = db.query(models.Deliveries)
    query = query.filter(and_(models.Deliveries.delivery_id == delivery_id))
    deliveries_edited_record = query.first()

    if deliveries_edited_record:
        for key, value in {
            "status": status,
            "order_id": order_id,
            "driver_id": driver_id,
            "delivery_id": delivery_id,
            "delivery_address": delivery_address,
        }.items():
            setattr(deliveries_edited_record, key, value)

        db.commit()
        db.refresh(deliveries_edited_record)

        deliveries_edited_record = (
            deliveries_edited_record.to_dict()
            if hasattr(deliveries_edited_record, "to_dict")
            else vars(deliveries_edited_record)
        )
    res = {
        "deliveries_edited_record": deliveries_edited_record,
    }
    return res


async def delete_deliveries_delivery_id(db: Session, delivery_id: int):

    query = db.query(models.Deliveries)
    query = query.filter(and_(models.Deliveries.delivery_id == delivery_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        deliveries_deleted = record_to_delete.to_dict()
    else:
        deliveries_deleted = record_to_delete
    res = {
        "deliveries_deleted": deliveries_deleted,
    }
    return res
