from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/restaurants/')
async def get_restaurants(db: Session = Depends(get_db)):
    try:
        return await service.get_restaurants(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/user_id')
async def get_users_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/user_id/')
async def put_users_user_id(raw_data: schemas.PutUsersUserId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_user_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/user_id')
async def delete_users_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/menu_items/')
async def get_menu_items(db: Session = Depends(get_db)):
    try:
        return await service.get_menu_items(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/restaurants/restaurant_id')
async def get_restaurants_restaurant_id(restaurant_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_restaurants_restaurant_id(db, restaurant_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/restaurants/')
async def post_restaurants(raw_data: schemas.PostRestaurants, db: Session = Depends(get_db)):
    try:
        return await service.post_restaurants(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/restaurants/restaurant_id/')
async def put_restaurants_restaurant_id(raw_data: schemas.PutRestaurantsRestaurantId, db: Session = Depends(get_db)):
    try:
        return await service.put_restaurants_restaurant_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/restaurants/restaurant_id')
async def delete_restaurants_restaurant_id(restaurant_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_restaurants_restaurant_id(db, restaurant_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/orders/')
async def get_orders(db: Session = Depends(get_db)):
    try:
        return await service.get_orders(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/menu_items/menu_item_id')
async def get_menu_items_menu_item_id(menu_item_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_menu_items_menu_item_id(db, menu_item_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/menu_items/')
async def post_menu_items(raw_data: schemas.PostMenuItems, db: Session = Depends(get_db)):
    try:
        return await service.post_menu_items(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/menu_items/menu_item_id/')
async def put_menu_items_menu_item_id(raw_data: schemas.PutMenuItemsMenuItemId, db: Session = Depends(get_db)):
    try:
        return await service.put_menu_items_menu_item_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/menu_items/menu_item_id')
async def delete_menu_items_menu_item_id(menu_item_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_menu_items_menu_item_id(db, menu_item_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/order_items/')
async def get_order_items(db: Session = Depends(get_db)):
    try:
        return await service.get_order_items(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/orders/order_id')
async def get_orders_order_id(order_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_orders_order_id(db, order_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/orders/')
async def post_orders(raw_data: schemas.PostOrders, db: Session = Depends(get_db)):
    try:
        return await service.post_orders(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/orders/order_id/')
async def put_orders_order_id(raw_data: schemas.PutOrdersOrderId, db: Session = Depends(get_db)):
    try:
        return await service.put_orders_order_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/orders/order_id')
async def delete_orders_order_id(order_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_orders_order_id(db, order_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/deliveries/')
async def get_deliveries(db: Session = Depends(get_db)):
    try:
        return await service.get_deliveries(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/order_items/order_item_id')
async def get_order_items_order_item_id(order_item_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_order_items_order_item_id(db, order_item_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/order_items/')
async def post_order_items(raw_data: schemas.PostOrderItems, db: Session = Depends(get_db)):
    try:
        return await service.post_order_items(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/order_items/order_item_id/')
async def put_order_items_order_item_id(raw_data: schemas.PutOrderItemsOrderItemId, db: Session = Depends(get_db)):
    try:
        return await service.put_order_items_order_item_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/order_items/order_item_id')
async def delete_order_items_order_item_id(order_item_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_order_items_order_item_id(db, order_item_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/deliveries/delivery_id')
async def get_deliveries_delivery_id(delivery_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_deliveries_delivery_id(db, delivery_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/deliveries/')
async def post_deliveries(raw_data: schemas.PostDeliveries, db: Session = Depends(get_db)):
    try:
        return await service.post_deliveries(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/deliveries/delivery_id/')
async def put_deliveries_delivery_id(raw_data: schemas.PutDeliveriesDeliveryId, db: Session = Depends(get_db)):
    try:
        return await service.put_deliveries_delivery_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/deliveries/delivery_id')
async def delete_deliveries_delivery_id(delivery_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_deliveries_delivery_id(db, delivery_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

