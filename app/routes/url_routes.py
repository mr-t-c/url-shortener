from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.url import URLCreate, URLResponse
from app.services.url_service import create_short_url

router = APIRouter()

@router.post("/urls/", response_model=URLResponse)
def create_url(request: URLCreate, db: Session = Depends(get_db)):
    new_url = create_short_url(
        db=db,
        original_url=request.original_url,
        custom_alias=request.custom_alias,
        expiry_at=request.expiry_at
    )

    return new_url