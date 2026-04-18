from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Maker, Tool, MakerResponse

router = APIRouter(prefix="/makers", tags=["makers"])

@router.get("/{username}", response_model=MakerResponse)
async def get_maker(username: str):
    db: Session = get_db()
    maker = db.query(Maker).filter(Maker.username == username).first()
    if not maker:
        raise HTTPException(status_code=404, detail="Maker not found")
    return MakerResponse.from_orm(maker)

@router.get("/{username}/tools")
async def get_maker_tools(username: str):
    db: Session = get_db()
    
    maker = db.query(Maker).filter(Maker.username == username).first()
    if not maker:
        raise HTTPException(status_code=404, detail="Maker not found")
    
    tools = db.query(Tool).filter(Tool.maker_id == maker.id).all()
    
    return {
        "maker": MakerResponse.from_orm(maker),
        "tools": [
            {
                "id": tool.id,
                "name": tool.name,
                "slug": tool.slug,
                "description": tool.description,
                "category": tool.category,
                "url": tool.url,
                "upvotes": tool.upvotes,
                "created_at": tool.created_at
            }
            for tool in tools
        ]
    }