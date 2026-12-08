from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import update

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from api import schemas
from database import get_db, models
# from models import topics
from security import get_current_user

router = APIRouter()

@router.post("/post/{post_id}/reaction", response_model=schemas.ReactResponse)
def post_reaction(post_id: int, react_type:schemas.ReactPost,
                current_user: models.User = Depends(get_current_user),
                                db: Session = Depends(get_db)):
    # Create a database user.
    returned_post = db.query(models.Post).filter(models.Post.post_id == post_id).first()
    if not returned_post:
        raise HTTPException(status_code=404, detail="Post not found")
    if returned_post.username == current_user.username:
        raise HTTPException(status_code=403, detail="You can't like your own post!")
    if returned_post.expiration_ts < datetime.now():
        raise HTTPException(status_code=409, detail="This post is expired!")

    returned_reaction = (db.query(models.Reaction).filter(models.Reaction.post_id == post_id)
                         .filter(models.Reaction.username == current_user.username).first())
    if returned_reaction:
        db.delete(returned_reaction)
        db.flush()

    db_react = models.Reaction(
        username=current_user.username,
        post_id=post_id,
        reaction_type=react_type.value
    )
    db.add(db_react)
    db.commit()
    db.refresh(db_react)

    reactions_query = (db.query(models.Reaction.reaction_type)
                       .filter(models.Reaction.post_id == db_react.post_id))
    likes_count = reactions_query.filter(models.Reaction.reaction_type == "like").count()
    dislikes_count = reactions_query.filter(models.Reaction.reaction_type == "dislike").count()

    return {
        "post_id": db_react.post_id,
        "like_count": likes_count,
        "dislike_count": dislikes_count,
        }