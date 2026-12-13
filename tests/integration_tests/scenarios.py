from datetime import datetime, timedelta, tzinfo, timezone

import pytest

OLGA = {"username": "olga@", "email": "olga@example.com", "password": "secret123"}
NICK = {"username": "nick", "email": "nick@example.com", "password": "apples"}
MARY = {"username": "mary", "email": "mary@example.com", "password": "bananas"}
NESTOR = {"username": "nestor1", "email": "nestor@example.com", "password": "pears!"}
CHECK_SUCCESS = True

@pytest.fixture
def all_four_register(client):
    olga_reg = client.post("/auth/register", json=OLGA)
    nick_reg = client.post("/auth/register", json=NICK)
    mary_reg = client.post("/auth/register", json=MARY)
    nest_reg = client.post("/auth/register", json=NESTOR)
    yield olga_reg, nick_reg, mary_reg, nest_reg


@pytest.fixture
def all_four_login(client, all_four_register):
    olga_login = client.post("/auth/login", json={"username":OLGA["username"], "password":OLGA["password"]})
    nick_login = client.post("/auth/login", json={"username":NICK["username"], "password":NICK["password"]})
    mary_login = client.post("/auth/login", json={"username":MARY["username"], "password":MARY["password"]})
    nestor_login = client.post("/auth/login", json = {"username": NESTOR["username"], "password": NESTOR["password"]})
    return olga_login, nick_login, mary_login, nestor_login


olga_post = {"title": "The Importance of AI",
             "body": "As generative models start to cause am impact....",
             "topics": ["Tech"],
             "expires_at":  "2051-03-01T12:00:00Z",
             }
nick_post = {"title": "HPC Modernisation",
             "body": "With the rising costs of compute....",
             "topics": ["Tech"],
             "expires_at": datetime.strftime(datetime(year=2051, month=1, day=1, hour=1, tzinfo=timezone.utc), "%Y-%m-%d %H:%M:%S%z"),
             }
mary_post = {"title": "BDT optimisations at the LHC",
             "body": "Millisecond analysis of Tau Neutrino Collisions",
             "topics": ["Tech"],
             "expires_at": "2051-06-01T12:00:00Z",
             }
nestor_post = {"title": "Dentistry in the Philosophical Age",
             "body": "Theoretical Dentistry is Revolutionising Old Age care as....",
             "topics": ["Health"],
             "expires_at": datetime.strftime(datetime.now(tz=timezone.utc) + timedelta(minutes=60), "%Y-%m-%dT%H:%M:%S%z"),
             }
nestor_sports_post = {"title": "Physiotherapy in a Post Truth Era",
             "body": "Pain is Imaginary. Your body is a cage...",
             "topics": ["Sport"],
             "expires_at": datetime.strftime(datetime.now(tz=timezone.utc) + timedelta(minutes=2), "%Y-%m-%dT%H:%M:%S%z"),
             }

@pytest.fixture
def add_tech_posts(client, all_four_login):
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    olga_post_r = client.post("post",
                              headers={"Authorization": f"Bearer {olga_token}"},
                              json=olga_post
                              )
    nick_post_r = client.post("post",
                              headers={"Authorization": f"Bearer {nick_token}"},
                              json=nick_post
                              )
    mary_post_r = client.post("post",
                              headers={"Authorization": f"Bearer {mary_token}"},
                              json=mary_post
                              )
    return olga_post_r, nick_post_r, mary_post_r

@pytest.fixture
def add_reactions_to_tech_post(client, add_tech_posts, all_four_login):
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    mary_post_id = mary_post_r.json()['post_id']
    nick_post_id = nick_post_r.json()['post_id']

    nick_react = client.post(f"post/{mary_post_id}/reaction",
                             headers={"Authorization": f"Bearer {nick_token}"},
                       json={"value": "like"}
                             )
    olga_react = client.post(f"post/{mary_post_id}/reaction",
                            headers={"Authorization": f"Bearer {olga_token}"},
                            json={"value": "like"}
                            )
    nestor_like = client.post(f"post/{nick_post_id}/reaction",
                             headers={"Authorization": f"Bearer {nest_token}"},
                             json={"value": "like"}
                             )
    nestor_dislike = client.post(f"post/{mary_post_id}/reaction",
                                headers={"Authorization": f"Bearer {nest_token}"},
                                json={"value": "dislike"}
                                )

    if CHECK_SUCCESS:
        assert nick_react.status_code == 200
        assert olga_react.status_code == 200
        assert nestor_like.status_code == 200
        assert nestor_dislike.status_code == 200

    return nick_react, olga_react, nestor_like, nestor_dislike

@pytest.fixture
def add_comments_to_tech_post(client, add_tech_posts, all_four_login):
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    mary_post_id = mary_post_r.json()['post_id']

    nick_comment_1= client.post(f"post/{mary_post_id}/comment",
                             headers={"Authorization": f"Bearer {nick_token}"},
                       json={"body": "What an interesting read! Do you have any additional references"}
                             )
    olga_comment_1 = client.post(f"post/{mary_post_id}/comment",
                                 headers={"Authorization": f"Bearer {olga_token}"},
                                 json={"body": "Another great article!"}
                                 )
    olga_comment_2 = client.post(f"post/{mary_post_id}/comment",
                            headers={"Authorization": f"Bearer {olga_token}"},
                            json={"body": "The author has linked posts in profile"}
                            )
    nick_comment_2 = client.post(f"post/{mary_post_id}/comment",
                                 headers={"Authorization": f"Bearer {nick_token}"},
                                 json={"body": "Thanks Olga!"}
                                 )
    if CHECK_SUCCESS:
        assert nick_comment_1.status_code == 201
        assert olga_comment_1.status_code == 201
        assert olga_comment_2.status_code == 201
        assert nick_comment_2.status_code == 201
    return nick_comment_1, olga_comment_1, olga_comment_2, nick_comment_2

@pytest.fixture
def add_health_post(client, all_four_login):
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    nest_post_r = client.post("post",
                              headers={"Authorization": f"Bearer {nest_token}"},
                              json=nestor_post
                              )
    if CHECK_SUCCESS:
        print(nest_post_r.text)
        assert nest_post_r.status_code == 201
    return nest_post_r

@pytest.fixture
def add_comments_to_health_post(client, add_health_post, all_four_login):
    nest_post_r = add_health_post
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    nestor_post_id = nest_post_r.json()['post_id']

    mary_comment_1= client.post(f"post/{nestor_post_id}/comment",
                             headers={"Authorization": f"Bearer {mary_token}"},
                       json={"body": "Hello would you be interested in a PhD project on AstroDentistry?"}
                             )
    if CHECK_SUCCESS:
        print(mary_comment_1.text)
        assert mary_comment_1.status_code == 201
    return mary_comment_1

@pytest.fixture
def add_sports_post(client, all_four_login):
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    nest_post_r = client.post("post",
                              headers={"Authorization": f"Bearer {nest_token}"},
                              json=nestor_sports_post
                              )
    return nest_post_r