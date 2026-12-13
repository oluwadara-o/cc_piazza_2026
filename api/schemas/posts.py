# Create a post
from datetime import datetime
from typing import Optional, List, Literal, Any

from pydantic import BaseModel, Field, AwareDatetime

allowed_topics       = Literal['Politics', 'Health', 'Sport', 'Tech']
allowed_topics_lower = Literal['politics', 'health', 'sport', 'tech']

class PostCreate(BaseModel):
    title: str = Field(min_length=3, max_length=500)
    body: str = Field(min_length=3)
    topics: Optional[List[allowed_topics]] = Field(default=[])
    expires_at: AwareDatetime

class PostCreateResponse(BaseModel):
    post_id: int
    title: str = Field(min_length=3, max_length=500)
    topics: List[str] = Field(default=[])
    expires_at: datetime
    username: str

class PostBrowse(BaseModel):
    topic: Optional[str] = Field(default=None)

class PostBrowseSingleResponse(BaseModel):
    post_id: int
    author: str
    title: str
    body: str
    creation_ts: datetime
    expiration_ts: datetime
    expiration_status: Literal['Expired', 'Live']
    like_count: int
    dislike_count: int
    comments: List[str]

class PostBrowseResponse(BaseModel):
    posts : List[PostBrowseSingleResponse]