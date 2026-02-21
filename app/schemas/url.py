from pydantic import HttpUrl, BaseModel
from datetime import datetime
from typing import Optional

#urlcreate -> request body validation
class URLCreate(BaseModel): 
    original_url : HttpUrl
    custom_alias : Optional[str] = None
    expiry_at : Optional[datetime] = None

#urlresponse -> what api returns
class URLResponse(BaseModel):
    short_code : str
    original_url : str
    created_at : datetime
    expiry_at : Optional[datetime]
    click_count : int