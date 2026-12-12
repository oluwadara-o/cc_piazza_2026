from datetime import datetime, timedelta

import pytest

from tests.integration_tests.scenarios import all_four_register, all_four_login, add_tech_posts, olga_post, nick_post

nestor_sports_post = {"title": "Physiotherapy in a Post Truth Era",
             "body": "Pain is Imaginary. Your body is a cage...",
             "topics": ["Sport"],
             "expires_at": datetime.strftime(datetime.now() + timedelta(minutes=2), "%Y-%m-%d %H:%M:%S"),
             }

@pytest.fixture
def add_sports_post(client, all_four_login):
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    nest_post_r = client.post("post",
                              headers={"Authorization": f"Bearer {nest_token}"},
                              json=nestor_sports_post
                              )
    return nest_post_r

def test_single_post_get(client_db, add_tech_posts, all_four_login):
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    mary_post_id = mary_post_r.json()['post_id']
    get_mary_post = client.get(f"post/{mary_post_id}",
                             headers={"Authorization": f"Bearer {olga_token}"}
                             )
    assert get_mary_post.status_code == 200

def test_empty_comments_denied(client, add_sports_post, all_four_login):
    """Attempt empty comments on Sports post"""
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    olga_comment_1 = client.post(f"post/{1}/comment",
                                 headers={"Authorization": f"Bearer {olga_token}"},
                                 json={"body": ""}
                             )

    print(olga_comment_1.text)
    assert olga_comment_1.status_code == 422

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


#invalid input, missing resources


def test_topic_logic(client, all_four_login):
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