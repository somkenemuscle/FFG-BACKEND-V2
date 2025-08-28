from fastapi import APIRouter, HTTPException
from models.user import User
from models.equipment import Equipment
from models.membership import MembershipPlan
from models.booking import Booking

router = APIRouter(prefix="/admin", tags=["Admin"])


# ✅ Add a new trainer
@router.post("/add-trainer")
async def add_trainer(fullname: str, email: str, phoneNumber: str, profile_picture: str = None, field: str = None):
    try:
        if not fullname or not email or not phoneNumber:
            raise HTTPException(status_code=400, detail="All fields are required")

        existing = User.objects(email=email).first()
        if existing:
            raise HTTPException(status_code=400, detail="User with this email already exists")

        trainer = User(
            fullname=fullname,
            email=email,
            phoneNumber=phoneNumber,
            profile_picture=profile_picture,
            field=field,
            role="trainer"
        ).save()

        return {"message": "Trainer created successfully", "trainer": trainer.to_mongo().to_dict()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating trainer: {str(e)}")


# ✅ Delete a trainer
@router.delete("/delete-trainer/{trainerId}")
async def delete_trainer(trainerId: str):
    try:
        trainer = User.objects(id=trainerId, role="trainer").first()
        if not trainer:
            raise HTTPException(status_code=404, detail="Trainer not found")

        trainer.delete()
        return {"message": "Trainer deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting trainer: {str(e)}")


# ✅ Get all trainers
@router.get("/trainers")
async def get_all_trainers():
    try:
        trainers = User.objects(role="trainer").exclude("password")
        return {"success": True, "data": [t.to_mongo().to_dict() for t in trainers]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching trainers: {str(e)}")


# ✅ Get all customers
@router.get("/customers")
async def get_all_customers():
    try:
        customers = User.objects(role="customer").exclude("password")
        return {"success": True, "data": [c.to_mongo().to_dict() for c in customers]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching customers: {str(e)}")


# ✅ Add equipment
@router.post("/add-equipment")
async def add_equipment(name: str, image: str):
    try:
        existing = Equipment.objects(name=name).first()
        if existing:
            raise HTTPException(status_code=400, detail="Equipment with this name already exists")

        equipment = Equipment(name=name, image=image).save()
        return {"success": True, "message": "Equipment added successfully", "data": equipment.to_mongo().to_dict()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error adding equipment: {str(e)}")


# ✅ Delete equipment
@router.delete("/delete-equipment/{id}")
async def delete_equipment(id: str):
    try:
        equipment = Equipment.objects(id=id).first()
        if not equipment:
            raise HTTPException(status_code=404, detail="Equipment not found")

        equipment.delete()
        return {"success": True, "message": "Equipment deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting equipment: {str(e)}")


# ✅ Get all equipments
@router.get("/equipments")
async def get_all_equipments():
    try:
        equipments = Equipment.objects.order_by("-createdAt")
        return {"success": True, "count": len(equipments), "data": [eq.to_mongo().to_dict() for eq in equipments]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching equipments: {str(e)}")


# ✅ Get all membership plans
@router.get("/membership-plans")
async def get_all_plans():
    try:
        plans = MembershipPlan.objects.order_by("durationInMonths")
        return {"success": True, "count": len(plans), "data": [p.to_mongo().to_dict() for p in plans]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching plans: {str(e)}")


# ✅ Get membership plan by ID
@router.get("/membership-plans/{id}")
async def get_plan_by_id(id: str):
    try:
        plan = MembershipPlan.objects(id=id).first()
        if not plan:
            raise HTTPException(status_code=404, detail="Plan not found")
        return {"success": True, "data": plan.to_mongo().to_dict()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching plan: {str(e)}")


# ✅ Add a membership plan
@router.post("/membership-plans")
async def add_membership_plan(name: str, type: str, durationInMonths: int, price: float, description: str = None):
    try:
        existing = MembershipPlan.objects(name=name).first()
        if existing:
            raise HTTPException(status_code=400, detail="Plan with this name already exists")

        new_plan = MembershipPlan(
            name=name,
            type=type,
            durationInMonths=durationInMonths,
            price=price,
            description=description
        ).save()

        return {"success": True, "message": "Membership plan added successfully", "data": new_plan.to_mongo().to_dict()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error adding membership plan: {str(e)}")


# ✅ Delete a membership plan
@router.delete("/delete-membership-plan/{id}")
async def delete_membership_plan(id: str):
    try:
        plan = MembershipPlan.objects(id=id).first()
        if not plan:
            raise HTTPException(status_code=404, detail="Membership plan not found")

        plan.delete()
        return {"success": True, "message": "Membership plan deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting membership plan: {str(e)}")


# ✅ Get all bookings with user and plan details
@router.get("/bookings")
async def get_all_bookings():
    try:
        bookings = Booking.objects.order_by("-createdAt")
        # Note: MongoEngine ReferenceFields don't auto-populate like Mongoose.
        # You’d manually expand if you want full user/plan data.
        return {"success": True, "data": [b.to_mongo().to_dict() for b in bookings]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching bookings: {str(e)}")
