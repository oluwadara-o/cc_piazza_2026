import time

from freezegun import freeze_time

import database.models as models
from .scenarios import  MARY, NICK, OLGA, NESTOR, mary_post, nick_post, olga_post, nestor_post, nestor_sports_post

def test_tc08_likes(client_db, add_tech_posts, all_four_login):
    """Nick and Olga like Mary’s post"""
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    mary_post_id = mary_post_r.json()['post_id']

    nick_react = client.post(f"post/{mary_post_id}/reaction",
                             headers={"Authorization": f"Bearer {nick_token}"},
                             json={"value": "like"}
                             )
    olga_react = client.post(f"post/{mary_post_id}/reaction",
                             headers={"Authorization": f"Bearer {olga_token}"},
                             json={"value": "like"}
                             )
    assert nick_react.status_code == 200
    assert olga_react.status_code == 200

def test_tc09_likes_and_dislikes(client_db, add_tech_posts, all_four_login):
    """Nestor likes Nick’s post and dislikes Mary’s post"""
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    mary_post_id = mary_post_r.json()['post_id']
    nick_post_id = nick_post_r.json()['post_id']

    nestor_like = client.post(f"post/{nick_post_id}/reaction",
                              headers={"Authorization": f"Bearer {nest_token}"},
                              json={"value": "like"}
                              )
    nestor_dislike = client.post(f"post/{mary_post_id}/reaction",
                                 headers={"Authorization": f"Bearer {nest_token}"},
                                 json={"value": "dislike"}
                                 )
    assert nestor_like.status_code == 200
    assert nestor_dislike.status_code == 200

def test_tc10_like_counts(client_db, add_tech_posts, add_reactions_to_tech_post):
    """Counts show Mary with two likes and one dislike, and Nick with one like"""
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    nick_react, olga_react, nestor_like, nestor_dislike = add_reactions_to_tech_post

    db = next(db_gen_func())

    mary_reaction_query = (db.query(models.Reaction)
                               .filter(models.Reaction.post_id == mary_post_r.json()["post_id"]))
    assert mary_reaction_query.filter(models.Reaction.reaction_type == "like").count() == 2
    assert mary_reaction_query.filter(models.Reaction.reaction_type == "dislike").count() == 1

    nick_reaction_query = (db.query(models.Reaction)
                           .filter(models.Reaction.post_id == nick_post_r.json()["post_id"]))
    assert nick_reaction_query.filter(models.Reaction.reaction_type == "like").count() == 1
    assert nick_reaction_query.count() == 1


def test_tc11_author_cant_like_own_post(client_db, add_tech_posts, all_four_login):
    """Mary’s attempt to like her own post is rejected"""
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    mary_post_id = mary_post_r.json()['post_id']

    mary_react = client.post(f"post/{mary_post_id}/reaction",
                             headers={"Authorization": f"Bearer {mary_token}"},
                             json={"value": "like"}
                             )

    assert mary_react.status_code == 403

def test_repeated_switched_reactions(client, add_sports_post, all_four_login):
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    nick_react = client.post(f"post/1/reaction",
                             headers={"Authorization": f"Bearer {nick_token}"},
                             json={"value": "like"}
                             )
    assert nick_react.status_code == 200
    nick_react_json = nick_react.json()
    assert nick_react_json["like_count"] == 1
    assert nick_react_json["dislike_count"] == 0

    # Switched reactions
    nick_react = client.post(f"post/1/reaction",
                             headers={"Authorization": f"Bearer {nick_token}"},
                             json={"value": "dislike"}
                             )
    assert nick_react.status_code == 200
    nick_react_json = nick_react.json()
    assert nick_react_json["like_count"] == 0
    assert nick_react_json["dislike_count"] == 1

    # Duplicate reactions
    nick_react = client.post(f"post/1/reaction",
                             headers={"Authorization": f"Bearer {nick_token}"},
                             json={"value": "dislike"}
                             )
    assert nick_react.status_code == 200
    nick_react_json = nick_react.json()
    assert nick_react_json["like_count"] == 0
    assert nick_react_json["dislike_count"] == 1