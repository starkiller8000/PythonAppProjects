# describe the content of the database
# declare how data should be stored in the database
from sqlalchemy import Boolean, Column, Integer, String

from .database import Base

class URL(Base): # database model
    __tablename__ = "urls"

    id = Column(Integer, primary_key=True) #primary_key: don’t need to provide a unique argument
    key = Column(String, unique=True, index=True) #random string that’ll be part of the shortened URL
    secret_key = Column(String, unique=True, index=True) #provide a secret key to the user to manage their shortened URL and see statistics
    target_url = Column(String, index=True) #store the URL strings for which the app provides shortened URLs
    is_active = Column(Boolean, default=True)
    clicks = Column(Integer, default=0)
    # If you only accepted unique values for this database field, 
    # then you’d prevent different users 
    # from forwarding to the same URL.