from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    role: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    role: Optional[str]=None
    class Config:
        from_attributes = True


class Restaurants(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    contact_info: Optional[str]=None


class ReadRestaurants(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    contact_info: Optional[str]=None
    class Config:
        from_attributes = True


class MenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None


class ReadMenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    customer_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    total_cost: Optional[float]=None
    status: Optional[str]=None


class ReadOrders(BaseModel):
    customer_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    total_cost: Optional[float]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    price_at_purchase: Optional[float]=None


class ReadOrderItems(BaseModel):
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    price_at_purchase: Optional[float]=None
    class Config:
        from_attributes = True


class Deliveries(BaseModel):
    order_id: Optional[int]=None
    driver_id: Optional[int]=None
    delivery_address: Optional[str]=None
    status: Optional[str]=None


class ReadDeliveries(BaseModel):
    order_id: Optional[int]=None
    driver_id: Optional[int]=None
    delivery_address: Optional[str]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    contact_details: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PostRestaurants(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutRestaurantsRestaurantId(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PostMenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[str]=None

    class Config:
        from_attributes = True



class PutMenuItemsMenuItemId(BaseModel):
    menu_item_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    customer_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    total_cost: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersOrderId(BaseModel):
    order_id: Optional[int]=None
    customer_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    total_cost: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    price_at_purchase: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsOrderItemId(BaseModel):
    order_item_id: Optional[int]=None
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    price_at_purchase: Optional[str]=None

    class Config:
        from_attributes = True



class PostDeliveries(BaseModel):
    order_id: Optional[int]=None
    driver_id: Optional[int]=None
    delivery_address: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutDeliveriesDeliveryId(BaseModel):
    delivery_id: Optional[int]=None
    order_id: Optional[int]=None
    driver_id: Optional[int]=None
    delivery_address: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True

