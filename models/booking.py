# models/booking.py
from odmantic import Model, Reference
from datetime import datetime
from typing import Optional
from enum import Enum

# Define status options (similar to enum in Mongoose)
class BookingStatus(str, Enum):
    active = "active"
    expired = "expired"
    cancelled = "cancelled"

# Assuming you have User and MembershipPlan models defined somewhere
# Example placeholders:
class User(Model):
    fullname: str

class MembershipPlan(Model):
    name: str
    duration: int

class Booking(Model):
    user: User = Reference()
    membershipPlan: MembershipPlan = Reference()
    startDate: datetime = datetime.utcnow()  # default to now
    endDate: datetime
    status: BookingStatus = BookingStatus.active

    class Config:
        collection = "bookings"
