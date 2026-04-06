from typing import List
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from schemas import BlogCreate,BlogOut,BlogUpdate, UserCreate, UserOut
from database import Base, get_db, engine
from models import Blog,User



Base.metadata.create_all(bind=engine)
api_router = APIRouter(prefix='/restaruant1')

