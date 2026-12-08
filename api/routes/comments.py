from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from api import schemas
from database import get_db, models
from security import get_current_user

router = APIRouter()


@router.post("/post/{post_id}/comment", response_model=schemas.CommentResponse, status_code=201)
def post_comment(post_id: int, comment:schemas.CommentCreate,
                current_user: models.User = Depends(get_current_user),
                                db: Session = Depends(get_db)):
    returned_post = db.query(models.Post).filter(models.Post.post_id == post_id).first()
    if not returned_post:
        raise HTTPException(status_code=404, detail="Post not found")
    print(datetime.now())
    if returned_post.expiration_ts < datetime.now():
        raise HTTPException(status_code=422, detail="This post is expired!")

    db_comment = models.Comment(
        username=current_user.username,
        post_id=post_id,
        comment_ts=datetime.now(),
        comment_text=comment.body
    )
    db.add(db_comment)

    db.commit()
    db.refresh(db_comment)
    return {
        "post_id": db_comment.post_id,
        "comment_text": db_comment.comment_text,
             }