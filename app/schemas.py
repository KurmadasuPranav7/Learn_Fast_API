from pydantic import BaseModel
from datetime import datetime
import uuid
from fastapi_users import schemas

class PostCreate(BaseModel):
    title: str
    content: str

class PostResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    caption: str
    url: str
    file_type: str
    file_name: str
    created_at: datetime

    model_config = {"from_attributes": True}

class UserRead(schemas.BaseUser[uuid.UUID]):
    pass

class UserCreate(schemas.BaseUserCreate):
    pass

class UserUpdate(schemas.BaseUserUpdate):
    pass