from pydantic import BaseModel, Field


class CommentCreate(BaseModel):
    body: str  = Field(min_length=3)

class CommentResponse(BaseModel):
    post_id: int
    comment_text: str = Field(min_length=3)