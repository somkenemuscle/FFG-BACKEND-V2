from fastapi import APIRouter, Depends, HTTPException
from datetime import datetime
from bson import ObjectId
from typing import List

from models.booking import Booking
from models.membership import MembershipPlan
from models.user import User
from auth.dependencies import get_current_user  # middleware to inject req.user

router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.post("/")
async def create_booking(
    membershipPlanId: str,
    startDate: str | None = None,
    current_user: User = Depends(get_current_user)
):
    try:
        # Find the membership plan
        plan = MembershipPlan.objects(id=ObjectId(membershipPlanId)).first()
        if not plan:
            raise HTTPException(status_code=404, detail="Plan not found")

        # Parse start date or use current date
        start = datetime.fromisoformat(startDate) if startDate else datetime.utcnow()

        # Calculate endDate from duration
        end = datetime(start.year, start.month, start.day)
        month = start.month + plan.durationInMonths
        year = start.year + (month - 1) // 12
        month = ((month - 1) % 12) + 1
        end = end.replace(year=year, month=month)

        # Create booking
        booking = Booking(
            user=current_user.id,
            membershipPlan=plan.id,
            startDate=start,
            endDate=end,
        ).save()

        # Populate (reload with references)
        booking.reload()
        return {"success": True, "data": booking.to_mongo().to_dict()}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating booking: {str(e)}")


@router.get("/")
async def get_user_bookings(current_user: User = Depends(get_current_user)):
    try:
        # Find bookings for this user and include membership info
        bookings = Booking.objects(user=current_user.id).order_by("-createdAt")

        if not bookings:
            raise HTTPException(status_code=404, detail="No bookings found for this user")

        return {
            "success": True,
            "data": [b.to_mongo().to_dict() for b in bookings]
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching bookings: {str(e)}")
