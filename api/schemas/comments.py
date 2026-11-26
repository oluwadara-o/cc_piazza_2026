from pydantic import BaseModel, Field


class CommentCreate(BaseModel):
    comment_text: str

class CommentResponse(BaseModel):
    post_id: int
    comment_text: str