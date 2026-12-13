from datetime import datetime, timedelta

import pytest

from tests.integration_tests.scenarios import all_four_register, all_four_login, add_tech_posts, olga_post, nick_post

def test_single_post_get(client_db, add_tech_posts, all_four_login):
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    mary_post_id = mary_post_r.json()['post_id']
    get_mary_post = client.get(f"post/{mary_post_id}",
                             headers={"Authorization": f"Bearer {olga_token}"}
                             )
    assert get_mary_post.status_code == 200

def test_topic_filtering(client_db, add_tech_posts, all_four_login):
    """Filter Out Expired Data"""
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]

    # Additional post and test
    client.post("post",
                              headers={"Authorization": f"Bearer {mary_token}"},
                              json={"title": "Counter Variance Philosophy",
                                     "body": "Latin Latin Latin",
                                     "topics": ["Physics"],
                                     "expires_at": datetime.strftime(datetime.now() - timedelta(hours=24), "%Y-%m-%d %H:%M:%S"),
                                     }
                              )
    client.post("post",
                headers={"Authorization": f"Bearer {mary_token}"},
                json={"title": "Neutrino Collision Filtering at LHC",
                      "body": "Latin Latin Latin",
                      "topics": ["Tech", "Physics"],
                      "expires_at": datetime.strftime(datetime.now() - timedelta(hours=1), "%Y-%m-%d %H:%M:%S"),
                      }
                )
    tech_browse = client.get("post?topic=Tech&status=Live",
                             headers={"Authorization": f"Bearer {olga_token}"}
                             )
    assert len(tech_browse.json()['posts']) == 3


def test_topic_logic(client, all_four_login):
    """Browse empty topics and equal rankings"""
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]

    #multiple-topic posts, ranking ties and empty ranking results

    olga_post_r = client.post("post",
                              headers={"Authorization": f"Bearer {olga_token}"},
                              json={**olga_post, "topics": ["Health", "Sport"]}
                              )
    assert olga_post_r.status_code == 201
    assert olga_post_r.json()["post_id"] == 1
    nick_post_r = client.post("post",
                              headers={"Authorization": f"Bearer {nick_token}"},
                              json={**nick_post, "topics": ["Health"]}
                              )
    assert nick_post_r.status_code == 201
    assert nick_post_r.json()["post_id"] == 2


    nick_post_dislike = client.post(f"post/2/reaction",
                                 headers={"Authorization": f"Bearer {nest_token}"},
                                 json={"value": "dislike"}
                                 )
    olga_post_like = client.post(f"post/1/reaction",
                                 headers={"Authorization": f"Bearer {nest_token}"},
                                 json={"value": "like"}
                                 )
    health_browse = client.get("topics/Health/most-active",
                             headers={"Authorization": f"Bearer {nest_token}"}
                             )
    assert health_browse.status_code == 200
    assert len(health_browse.json()["posts"]) == 1
    assert health_browse.json()["posts"][0]["post_id"] == 2 # newest post wins in a draw

    tech_browse = client.get("topics/Tech/most-active",
                             headers={"Authorization": f"Bearer {nest_token}"}
                             )
    assert tech_browse.status_code == 200
    assert tech_browse.json()["posts"] == []