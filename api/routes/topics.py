from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func, desc

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from api import schemas
from api.routes.posts import get_post
from database import get_db, models
from security import get_current_user

router = APIRouter()

@router.get("/topics/{topic}/most-active", response_model=schemas.PostBrowseResponse)
def browse_post(topic: str,
                current_user: models.User = Depends(get_current_user),
                                db: Session = Depends(get_db)):
    # Get all the posts
    posts_topic_query = (db.query(models.Post.post_id, func.count(models.Reaction.username).label("count"))
                            .filter(models.Post.expiration_ts > datetime.now())
                           .join(models.Topic, models.Topic.post_id == models.Post.post_id)
                           .filter(models.Topic.topic_name == topic.lower())
                         .join(models.Reaction, models.Reaction.post_id == models.Post.post_id, isouter=True)
                         .group_by(models.Post.post_id)
                         .order_by( desc("count"), desc(models.Post.creation_ts), models.Post.post_id,)
                           )
    print(posts_topic_query.all())

    post = posts_topic_query.first()
    if post:
        return {"posts" : [get_post(post[0], db)]}
    else:
        return {"posts" : []}