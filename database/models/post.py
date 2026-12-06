from sqlalchemy import Column, Integer, String, ForeignKey, DateTime

from . import Base, User


class Post(Base):
    __tablename__ = "posts"

    post_id = Column(Integer, primary_key=True, index=True)
    username = Column(String, ForeignKey(User.username), nullable=False)

    title = Column(String, nullable=False)
    body = Column(String, nullable=False)
    creation_ts = Column(DateTime, nullable=False)
    expiration_ts = Column(DateTime, nullable=False)