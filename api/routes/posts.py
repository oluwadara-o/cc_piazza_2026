from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from api import schemas
from api.schemas import PostBrowseResponse, PostBrowseSingleResponse
from database import get_db, models
from security import get_current_user

router = APIRouter()


@router.post("/post", response_model=schemas.PostCreateResponse, status_code=201)
def create_post(post: schemas.PostCreate,
                current_user: models.User = Depends(get_current_user),
                                db: Session = Depends(get_db)):
    # Create a database user.
    # The password is hashed before it is stored.
    db_post = models.Post(
        title=post.title,
        body=post.body,
        creation_ts=datetime.now(),
        expiration_ts=post.expires_at,
        username=current_user.username,
    )
    db.add(db_post)

    db.flush()
    topic_list = []
    for topic in post.topics:
        db_topics = models.Topic(
            topic_name=topic.lower(),
            post_id=db_post.post_id,
        )
        db.add(db_topics)
        topic_list.append(db_topics.topic_name)

    db.commit()
    db.refresh(db_post)
    return {"post_id": db_post.post_id,
            "title": db_post.title,
             "topics": topic_list,
             "expires_at": db_post.expiration_ts,
             "username": current_user.username
             }

def structure_post(db, post):
    reactions_query = (db.query(models.Reaction.reaction_type)
                       .filter(models.Reaction.post_id == post.post_id))
    likes_count = reactions_query.filter(models.Reaction.reaction_type == "like").count()
    dislikes_count = reactions_query.filter(models.Reaction.reaction_type == "dislike").count()
    comments_query = (db.query(models.Comment)
                      .filter(models.Comment.post_id == post.post_id)
                      .order_by(models.Comment.comment_ts.desc()).all())
    comments_list = [comment.comment_text for comment in comments_query]
    status = 'Live' if post.expiration_ts < datetime.now() else 'Expired'
    return {
        "post_id": post.post_id,
        "author": post.username,
        "title": post.title,
        "body": post.body,
        "creation_ts": post.creation_ts,
        "expiration_ts": post.expiration_ts,
        "expiration_status": status,
        "like_count": likes_count,
        "dislike_count": dislikes_count,
        "comments": comments_list,
    }

@router.get("/post", response_model=PostBrowseResponse)
def browse_post(topic: Optional[str] = None, status: Optional[str] = None,
                current_user: models.User = Depends(get_current_user),
                                db: Session = Depends(get_db)):
    # Get all the posts
    posts_query = db.query(models.Post)
    posts_to_return = []
    if topic:
        # Overwrite posts_query with new query for simplicity as no filter is applied yet
        posts_query = (posts_query
                       .join(models.Topic, models.Topic.post_id == models.Post.post_id)
                       .filter(models.Topic.topic_name == topic.lower()))
    if status and status.lower() == "live":
        posts_query = posts_query.filter(models.Post.expiration_ts > datetime.now())
    posts = posts_query.all()

    for post in posts:
        post_output = structure_post(db, post)
        posts_to_return.append(post_output)

    return {"posts": posts_to_return}


@router.get("/post/{post_id}", response_model=PostBrowseSingleResponse)
def browse_post(post_id: int,
                current_user: models.User = Depends(get_current_user),
                                db: Session = Depends(get_db)):
    return get_post(post_id, db)

def get_post(post_id: int, db: Session = Depends(get_db)):
    # Get all the posts
    posts_query = db.query(models.Post).filter(models.Post.post_id == post_id).first()
    if posts_query:
        post_output = structure_post(db, posts_query)
        return post_output
    else:
        raise HTTPException(status_code=404, detail="Post not found")


