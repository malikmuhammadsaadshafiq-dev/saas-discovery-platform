from fastapi import APIRouter, HTTPException, Query, Request
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from sqlalchemy.exc import IntegrityError
from typing import List, Optional
import uuid

from ..database import get_db
from ..models import Tool, Maker, Vote, ToolCreate, ToolResponse, PaginatedToolsResponse
from ..utils import generate_unique_slug, get_client_ip

router = APIRouter(prefix="/tools", tags=["tools"])

@router.post("/submit", response_model=ToolResponse)
async def submit_tool(tool: ToolCreate, request: Request, db: Session = get_db()):
    # Rate limiting by IP
    client_ip = get_client_ip(request)
    
    # Simple flood protection - check last submission from this IP
    last_vote = db.query(Vote).filter(
        Vote.ip_address == client_ip
    ).order_by(Vote.created_at.desc()).first()
    
    if last_vote:
        from datetime import datetime, timedelta
        if datetime.utcnow() - last_vote.created_at < timedelta(minutes=5):
            raise HTTPException(status_code=429, detail="Rate limit exceeded. Try again later.")
    
    # Generate unique slug
    slug = generate_unique_slug(db, tool.name)
    
    # Handle maker
    maker = None
    if tool.maker_username:
        maker = db.query(Maker).filter(Maker.username == tool.maker_username).first()
        if not maker:
            maker = Maker(username=tool.maker_username)
            db.add(maker)
            db.flush()
    
    # Create tool
    db_tool = Tool(
        name=tool.name,
        slug=slug,
        description=tool.description,
        category=tool.category,
        url=tool.url,
        screenshot_url=tool.screenshot_url,
        twitter_handle=tool.twitter_handle,
        stack=tool.stack,
        maker_id=maker.id if maker else None
    )
    
    try:
        db.add(db_tool)
        db.commit()
        db.refresh(db_tool)
        return ToolResponse.from_orm(db_tool)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Tool already exists")

@router.get("/", response_model=PaginatedToolsResponse)
async def list_tools(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    category: Optional[str] = None,
    sort: Optional[str] = Query(None, description="Options: newest, trending, upvotes")
):
    db: Session = get_db()
    
    query = db.query(Tool)
    
    if category:
        query = query.filter(Tool.category == category)
    
    # Sorting
    if sort == "newest":
        query = query.order_by(desc(Tool.created_at))
    elif sort == "trending":
        # Simple trending - most upvotes in last 7 days via Vote join
        from datetime import datetime, timedelta
        seven_days_ago = datetime.utcnow() - timedelta(days=7)
        
        trending_subquery = db.query(
            Vote.tool_id,
            func.count(Vote.id).label('recent_votes')
        ).filter(
            Vote.created_at >= seven_days_ago
        ).group_by(Vote.tool_id).subquery()
        
        query = query.outerjoin(trending_subquery, Tool.id == trending_subquery.c.tool_id)
        query = query.order_by(desc(func.coalesce(trending_subquery.c.recent_votes, 0)), desc(Tool.upvotes))
    else:
        query = query.order_by(desc(Tool.upvotes), desc(Tool.created_at))
    
    total = query.count()
    offset = (page - 1) * limit
    tools = query.offset(offset).limit(limit).all()
    
    return PaginatedToolsResponse(
        data=[ToolResponse.from_orm(tool) for tool in tools],
        total=total,
        page=page,
        limit=limit
    )

@router.get("/{slug}", response_model=ToolResponse)
async def get_tool(slug: str):
    db: Session = get_db()
    tool = db.query(Tool).filter(Tool.slug == slug).first()
    if not tool:
        raise HTTPException(status_code=404, detail="Tool not found")
    return ToolResponse.from_orm(tool)

@router.post("/{slug}/upvote")
async def upvote_tool(slug: str, request: Request):
    db: Session = get_db()
    client_ip = get_client_ip(request)
    
    tool = db.query(Tool).filter(Tool.slug == slug).first()
    if not tool:
        raise HTTPException(status_code=404, detail="Tool not found")
    
    # Check if IP already voted for this tool
    existing_vote = db.query(Vote).filter(
        Vote.tool_id == tool.id,
        Vote.ip_address == client_ip
    ).first()
    
    if existing_vote:
        raise HTTPException(status_code=429, detail="Already voted for this tool")
    
    # Add vote
    vote = Vote(tool_id=tool.id, ip_address=client_ip)
    db.add(vote)
    
    # Update tool upvotes
    tool.upvotes += 1
    
    try:
        db.commit()
        return {"message": "Successfully upvoted", "upvotes": tool.upvotes}
    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to process vote")