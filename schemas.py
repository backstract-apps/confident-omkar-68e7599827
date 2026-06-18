from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Messages(BaseModel):
    user_id: Optional[Union[int, float]]=None
    sender_name: Optional[str]=None
    sender_email: str
    subject: Optional[str]=None
    content: str
    is_email_sent: Optional[Union[int, float]]=None
    email_sent_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    user_id: Optional[Union[int, float]]=None
    sender_name: Optional[str]=None
    sender_email: str
    subject: Optional[str]=None
    content: str
    is_email_sent: Optional[Union[int, float]]=None
    email_sent_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: str
    job_title: Optional[str]=None
    company_name: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    links: Optional[str]=None
    booking_widget_url: Optional[str]=None
    theme_config: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: str
    job_title: Optional[str]=None
    company_name: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    links: Optional[str]=None
    booking_widget_url: Optional[str]=None
    theme_config: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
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



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    user_id: Optional[int]=None
    sender_name: Optional[str]=None
    sender_email: str = Field(..., max_length=255)
    subject: Optional[str]=None
    content: str = Field(..., max_length=100)
    is_email_sent: Optional[int]=None
    email_sent_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[int]=None
    full_name: str = Field(..., max_length=100)
    job_title: Optional[str]=None
    company_name: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    links: Optional[str]=None
    booking_widget_url: Optional[str]=None
    theme_config: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    full_name: str = Field(..., max_length=100)
    job_title: Optional[str]=None
    company_name: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    links: Optional[str]=None
    booking_widget_url: Optional[str]=None
    theme_config: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    sender_name: Optional[str]=None
    sender_email: str = Field(..., max_length=255)
    subject: Optional[str]=None
    content: str = Field(..., max_length=100)
    is_email_sent: Optional[Union[int, float]]=None
    email_sent_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
