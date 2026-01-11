"""
Announcements endpoints for the High School Management System API
"""

from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from pydantic import BaseModel

from ..database import announcements_collection

router = APIRouter(
    prefix="/announcements",
    tags=["announcements"]
)


class AnnouncementCreate(BaseModel):
    """Model for creating or updating an announcement"""
    text: str


@router.get("/current")
def get_current_announcement() -> Dict[str, Any]:
    """Get the current active announcement"""
    announcement = announcements_collection.find_one({"_id": "current"})
    
    if not announcement:
        return {"text": ""}
    
    return {
        "text": announcement.get("text", ""),
        "created_at": announcement.get("created_at")
    }


@router.post("/current")
def set_current_announcement(announcement: AnnouncementCreate) -> Dict[str, str]:
    """Set the current announcement (admin only)"""
    from datetime import datetime
    
    announcement_doc = {
        "_id": "current",
        "text": announcement.text,
        "created_at": datetime.utcnow().isoformat()
    }
    
    announcements_collection.replace_one(
        {"_id": "current"},
        announcement_doc,
        upsert=True
    )
    
    return {"message": "Announcement updated successfully"}


@router.delete("/current")
def clear_announcement() -> Dict[str, str]:
    """Clear the current announcement"""
    announcements_collection.delete_one({"_id": "current"})
    
    return {"message": "Announcement cleared successfully"}
