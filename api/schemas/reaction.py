from typing import Literal

from pydantic import BaseModel, Field


class ReactPost(BaseModel):
    value: Literal['like', 'dislike']

class ReactResponse(BaseModel):
    post_id: int
    like_count: int
    dislike_count: int