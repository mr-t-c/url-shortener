from sqlalchemy.orm import Session
from app.models.url import URL
from app.utils.base62 import encode_base62
from datetime import datetime

def create_short_url(db: Session, original_url: str, custom_alias: str = None, expiry_at: datetime = None):
    if custom_alias:
        short_code = custom_alias
    else:
        short_code = ""
    
    new_url = URL(
        original_url = str(original_url),
        short_code = short_code,
        expiry_at = expiry_at
    )

    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    if not(custom_alias):
        gen_code = encode_base62(new_url.id)
        new_url.short_code = gen_code
        db.commit()
        db.refresh(new_url)
    
    return new_url