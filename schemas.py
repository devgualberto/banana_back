# Schemas completos com validações e novos camposfrom pydantic import BaseModel
from datetime import datetime

class RoomCreate(BaseModel):
    name: str

class RoomOut(RoomCreate):
    id: int

    class Config:
        orm_mode = True

class ReservationCreate(BaseModel):
    room_id: int
    start_time: datetime
    end_time: datetime
    

class ReservationOut(ReservationCreate):
    id: int

    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str
