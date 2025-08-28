from fastapi import APIRouter
from motor.motor_asyncio import AsyncIOMotorClient
from models.admin import AdminCreateSchema, AdminLoginSchema, AdminResponseSchema
from services import admin_service

router = APIRouter(prefix="/admin", tags=["Admin"])

# MongoDB setup
client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client["library_db"]
admin_collection = db["admins"]

from fastapi import APIRouter, HTTPException, Depends
from bson import ObjectId
from typing import List

from utils.catch_async import handle_async_err
from controllers import admin_controller

router = APIRouter(prefix="/admin", tags=["Admin"])

# ✅ Get all trainers
@router.get("/trainers")
async def get_all_trainers():
    return await handle_async_err(admin_controller.get_all_trainers)

# ✅ Get all equipments
@router.get("/equipments")
async def get_all_equipments():
    return await handle_async_err(admin_controller.get_all_equipments)

# ✅ Get all customers
@router.get("/customers")
async def get_all_customers():
    return await handle_async_err(admin_controller.get_all_customers)

# ✅ Get all membership plans
@router.get("/membership-plans")
async def get_all_plans():
    return await handle_async_err(admin_controller.get_all_plans)

# ✅ Get membership plan by id
@router.get("/membership-plans/{id}")
async def get_plan_by_id(id: str):
    try:
        plan_id = ObjectId(id)
    except:
        raise HTTPException(status_code=400, detail="Invalid membership plan ID")
    return await handle_async_err(lambda: admin_controller.get_plan_by_id(plan_id))

# ✅ Get all bookings
@router.get("/bookings")
async def get_all_bookings():
    return await handle_async_err(admin_controller.get_all_bookings)

# ✅ Add membership plan
@router.post("/membership-plans")
async def add_membership_plan(plan: dict):
    return await handle_async_err(lambda: admin_controller.add_membership_plan(plan))

# ✅ Add trainer
@router.post("/add-trainer")
async def add_trainer(trainer: dict):
    return await handle_async_err(lambda: admin_controller.add_trainer(trainer))

# ✅ Add equipment
@router.post("/add-equipment")
async def add_equipment(equipment: dict):
    return await handle_async_err(lambda: admin_controller.add_equipment(equipment))

# ✅ Delete trainer
@router.delete("/delete-trainer/{trainer_id}")
async def delete_trainer(trainer_id: str):
    try:
        trainer_obj_id = ObjectId(trainer_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid trainer ID")
    return await handle_async_err(lambda: admin_controller.delete_trainer(trainer_obj_id))

# ✅ Delete equipment
@router.delete("/delete-equipment/{id}")
async def delete_equipment(id: str):
    try:
        equipment_obj_id = ObjectId(id)
    except:
        raise HTTPException(status_code=400, detail="Invalid equipment ID")
    return await handle_async_err(lambda: admin_controller.delete_equipment(equipment_obj_id))

# ✅ Delete membership plan
@router.delete("/delete-membership-plan/{id}")
async def delete_membership_plan(id: str):
    try:
        plan_obj_id = ObjectId(id)
    except:
        raise HTTPException(status_code=400, detail="Invalid plan ID")
    return await handle_async_err(lambda: admin_controller.delete_membership_plan(plan_obj_id))
