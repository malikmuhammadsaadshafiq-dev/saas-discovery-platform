from sqlalchemy import Column, Integer, String, Boolean, DateTime, JSON, ForeignKey, Index, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from pydantic import BaseModel, validator
from typing import List, Optional
from datetime import datetime

Base = declarative_base()

class Tool(Base):
    __tablename__ = "tools"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    slug = Column(String(255), unique=True, index=True, nullable=False)
    description = Column(Text)
    category = Column(String(100), index=True)
    url = Column(String(500))
    screenshot_url = Column(String(500))
    twitter_handle = Column(String(100))
    stack = Column(JSON)
    upvotes = Column(Integer, default=0)
    featured = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    maker_id = Column(Integer, ForeignKey("makers.id"))
    maker = relationship("Maker", back_populates="tools")
    
    __table_args__ = (Index('idx_tools_category_created', 'category', 'created_at'),)

class Maker(Base):
    __tablename__ = "makers"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True, nullable=False)
    email = Column(String(255))
    twitter = Column(String(100))
    
    tools = relationship("Tool", back_populates="maker")

class Vote(Base):
    __tablename__ = "votes"
    
    id = Column(Integer, primary_key=True, index=True)
    tool_id = Column(Integer, ForeignKey("tools.id"))
    ip_address = Column(String(45), index=True)
    created_at = Column(DateTime, default=func.now())
    
    tool = relationship("Tool")

class Category(Base):
    __tablename__ = "categories" 
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    slug = Column(String(100), unique=True, index=True, nullable=False)

# Pydantic models
class ToolCreate(BaseModel):
    name: str
    description: str
    category: str
    url: str 
    screenshot_url: Optional[str] = None
    twitter_handle: Optional[str] = None
    stack: Optional[List[str]] = []
    maker_username: Optional[str] = None
    
    @validator('name')
    def validate_name(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Name cannot be empty')
        return v.strip()
    
    @validator('url')
    def validate_url(cls, v):
        if not v.startswith(('http://', 'https://')):
            raise ValueError('Invalid URL format')
        return v

class ToolResponse(BaseModel):
    id: int
    name: str
    slug: str
    description: str
    category: str
    url: str
    screenshot_url: Optional[str]
    twitter_handle: Optional[str]
    stack: List[str]
    upvotes: int
    featured: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class PaginatedToolsResponse(BaseModel):
    data: List[ToolResponse]
    total: int
    page: int
    limit: int

class MakerResponse(BaseModel):
    id: int
    username: str
    email: Optional[str]
    twitter: Optional[str]
    
    class Config:
        from_attributes = True

class CategoryResponse(BaseModel):
    id: int
    name: str
    slug: str
    
    class Config:
        from_attributes = True