# define what data the API expected from the client and the server
from pydantic import BaseModel

class URLBase(BaseModel):
    target_url: str

class URL(URLBase):
    is_active: bool #activate/deactivate shortened URLs
    clicks: int #count how many times a shortened URL has been visited

    class Config:
        orm_mode = True #work with a database model

class URLInfo(URL): 
    # use the data in API without storing it in database
    url: str
    admin_url: str