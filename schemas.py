from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Bookings(BaseModel):
    service_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    mentee_name: str
    mentee_email: str
    mentee_phone: Optional[str]=None
    scheduled_at_dt: Optional[Any]=None
    status: Optional[str]=None
    payment_status: Optional[str]=None
    payment_reference: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBookings(BaseModel):
    service_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    mentee_name: str
    mentee_email: str
    mentee_phone: Optional[str]=None
    scheduled_at_dt: Optional[Any]=None
    status: Optional[str]=None
    payment_status: Optional[str]=None
    payment_reference: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    sender_type: str
    content: str
    sent_at_dt: Optional[Any]=None
    is_read: Optional[Union[int, float]]=None


class ReadMessages(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    sender_type: str
    content: str
    sent_at_dt: Optional[Any]=None
    is_read: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    title: str
    category: str
    duration_label: str
    price_inr: int
    is_popular: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    display_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadServices(BaseModel):
    title: str
    category: str
    duration_label: str
    price_inr: int
    is_popular: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    display_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Testimonials(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    mentee_name: str
    mentee_role: Optional[str]=None
    rating: int
    content: Optional[str]=None
    is_approved: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadTestimonials(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    mentee_name: str
    mentee_role: Optional[str]=None
    rating: int
    content: Optional[str]=None
    is_approved: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    service_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    mentee_name: str = Field(..., max_length=255)
    mentee_email: str = Field(..., max_length=255)
    mentee_phone: Optional[str]=None
    scheduled_at_dt: Optional[str]=None
    status: Optional[str]=None
    payment_status: Optional[str]=None
    payment_reference: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: str = Field(..., max_length=100)
    service_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    mentee_name: str = Field(..., max_length=255)
    mentee_email: str = Field(..., max_length=255)
    mentee_phone: Optional[str]=None
    scheduled_at_dt: Optional[str]=None
    status: Optional[str]=None
    payment_status: Optional[str]=None
    payment_reference: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    title: str = Field(..., max_length=255)
    category: str = Field(..., max_length=50)
    duration_label: str = Field(..., max_length=50)
    price_inr: Union[int, float] = Field(...)
    is_popular: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    display_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutServicesId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    category: str = Field(..., max_length=50)
    duration_label: str = Field(..., max_length=50)
    price_inr: Union[int, float] = Field(...)
    is_popular: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    display_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTestimonials(BaseModel):
    booking_id: Optional[int]=None
    mentee_name: str = Field(..., max_length=255)
    mentee_role: Optional[str]=None
    rating: int = Field(...)
    content: Optional[str]=None
    is_approved: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    booking_id: Optional[int]=None
    sender_type: str = Field(..., max_length=50)
    content: str = Field(..., max_length=100)
    sent_at_dt: Optional[str]=None
    is_read: Optional[int]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: str = Field(..., max_length=100)
    booking_id: Optional[int]=None
    sender_type: str = Field(..., max_length=50)
    content: str = Field(..., max_length=100)
    sent_at_dt: Optional[str]=None
    is_read: Optional[int]=None

    class Config:
        from_attributes = True



class PutTestimonialsId(BaseModel):
    id: str = Field(..., max_length=100)
    booking_id: Optional[Union[int, float]]=None
    mentee_name: str = Field(..., max_length=255)
    mentee_role: Optional[str]=None
    rating: Union[int, float] = Field(...)
    content: Optional[str]=None
    is_approved: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetServicesIdQueryParams(BaseModel):
    """Query parameter validation for get_services_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTestimonialsIdQueryParams(BaseModel):
    """Query parameter validation for get_testimonials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteServicesIdQueryParams(BaseModel):
    """Query parameter validation for delete_services_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTestimonialsIdQueryParams(BaseModel):
    """Query parameter validation for delete_testimonials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
