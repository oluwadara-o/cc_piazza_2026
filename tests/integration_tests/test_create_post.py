from datetime import datetime, timedelta

import database.models as models
from .scenarios import OLGA, NICK, MARY, all_four_register, all_four_login, olga_post, add_tech_posts, NESTOR


def test_tc03_reject_request_without_token(client, all_four_login):
    """Olga’s request without a token is rejected"""
    olga_login, nick_login, mary_login, nest_login = all_four_login
    profile = client.post("post",
                          json={"title": "Hello Calgary",
                                "body": "The Sunset Rises....",
                                "topics": ["Tech"],
                                "expires_at": datetime.strftime(datetime.now() + timedelta(hours=24),
                                                                "%Y-%m-%d %H:%M:%S%Z"),
                                "username": OLGA["username"]}
                          )
    assert profile.status_code == 401


def test_tc04_create_tech_post(client_db, all_four_login):
    """Olga creates a Tech post with an expiry timestamp"""
    client, db = client_db

    olga_login, nick_login, mary_login, nest_login = all_four_login
    token = olga_login.json()["access_token"]
    profile = client.post("post",
                          headers={"Authorization": f"Bearer {token}"},
                          json=olga_post
                          )
    print(profile.text)
    assert profile.status_code == 201

    db = db()
    db = next(db)

    assert db.query(models.Topic).first().topic_name == "tech"


def test_tc05_06_more_tech_posts(client_db, add_tech_posts):
    """
    Nick creates another Tech post
    Mary creates another Tech post
    """
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts

    assert nick_post_r.status_code == 201
    assert mary_post_r.status_code == 201
    assert olga_post_r.status_code == 201
    assert nick_post_r.json()["username"] == NICK["username"]
    assert mary_post_r.json()["username"] == MARY["username"]
    assert olga_post_r.json()["username"] == OLGA["username"]

    db = next(db_gen_func())

    topics = db.query(models.Topic).filter(models.Topic.topic_name == "tech").all()

    topic_results = [(topic.post_id, topic.topic_name) for topic in topics]
    expected_topic_results = [(1, "tech"), (2, "tech"), (3, "tech")]
    assert topic_results == expected_topic_results

    mapped_data = [(olga_post, olga_post_r)]
    for post, returned_post in mapped_data:
        db_title = db.query(models.Post).filter(models.Post.post_id == returned_post.json()["post_id"]).first().title
        assert db_title == olga_post["title"]
        db_body = db.query(models.Post).filter(models.Post.post_id == returned_post.json()["post_id"]).first().body
        assert db_body == olga_post["body"]

def test_tc14_add_health_posts(client, add_tech_posts, add_health_post):
    """Nestor creates a Health post"""
    nest_post = add_health_post

    assert nest_post.status_code == 201
    assert nest_post.json()["username"] == NESTOR["username"]
