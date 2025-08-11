from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    user_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    contact_details = Column(String, primary_key=False )
    role = Column(String, primary_key=False )


class Restaurants(Base):
    __tablename__ = 'restaurants'
    restaurant_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    contact_info = Column(String, primary_key=False )


class MenuItems(Base):
    __tablename__ = 'menu_items'
    menu_item_id = Column(Integer, primary_key=True, autoincrement=True )
    restaurant_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    price = Column(Float, primary_key=False )


class Orders(Base):
    __tablename__ = 'orders'
    order_id = Column(Integer, primary_key=True, autoincrement=True )
    customer_id = Column(Integer, primary_key=False )
    restaurant_id = Column(Integer, primary_key=False )
    total_cost = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )


class OrderItems(Base):
    __tablename__ = 'order_items'
    order_item_id = Column(Integer, primary_key=True, autoincrement=True )
    order_id = Column(Integer, primary_key=False )
    menu_item_id = Column(Integer, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    price_at_purchase = Column(Float, primary_key=False )


class Deliveries(Base):
    __tablename__ = 'deliveries'
    delivery_id = Column(Integer, primary_key=True, autoincrement=True )
    order_id = Column(Integer, primary_key=False )
    driver_id = Column(Integer, primary_key=False )
    delivery_address = Column(String, primary_key=False )
    status = Column(String, primary_key=False )


