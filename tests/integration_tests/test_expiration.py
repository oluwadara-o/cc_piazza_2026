from datetime import datetime, timedelta

from freezegun import freeze_time

from .scenarios import  MARY, NICK, OLGA, NESTOR, mary_post, nick_post, olga_post, nestor_post

def test_tc17_reaction_reject_after_expiry(client, add_tech_posts, add_health_post, add_comments_to_health_post, all_four_login):
    """Mary’s attempted reaction after its expiry is rejected"""
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    nest_post_r = add_health_post
    nestor_post_id = nest_post_r.json()['post_id']
    freezer = freeze_time("2050-01-01 12:00:01")
    freezer.start()
    mary_login = client.post("/auth/login",
                             json={"username": MARY["username"], "password": MARY["password"]})
    mary_token = mary_login.json()['access_token']
    mary_react = client.post(f"post/{nestor_post_id}/reaction",
                             headers={"Authorization": f"Bearer {mary_token}"},
                             json={"value": "like"}
                             )
    freezer.stop()
    print(mary_react.text)
    assert mary_react.status_code == 409


def test_tc18_expired_post_readable(client, add_tech_posts, add_health_post, add_comments_to_health_post):
    """The expired Health post remains readable with its existing comment"""
    nest_post_r = add_health_post
    print(nest_post_r)
    nestor_post_id = nest_post_r.json()['post_id']
    freezer = freeze_time("2050-01-14 12:00:01")
    freezer.start()
    olga_login = client.post("/auth/login",
                             json={"username": OLGA["username"], "password": OLGA["password"]})
    olga_token = olga_login.json()['access_token']
    nestor_browse = client.get(f"post/{nestor_post_id}",
                             headers={"Authorization": f"Bearer {olga_token}"}
                             )
    print(datetime.now())
    freezer.stop()
    print(nestor_browse.text)
    assert nestor_browse.status_code == 200
    nestor_post_json = nestor_browse.json()
    print(nestor_post_json)
    print(datetime.now())
    assert nestor_post_json["expiration_status"] == "Expired"
    assert nestor_post_json["like_count"] == 0
    assert nestor_post_json["dislike_count"] == 0
    assert len(nestor_post_json["comments"]) == 1

def test_tc19(client, all_four_login, add_tech_posts, add_comments_to_health_post):
    """Expired-post browsing for Sport returns an empty list when none exist"""
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]

    sport_browse = client.get("post?topic=Sport&status=Expired",
                               headers={"Authorization": f"Bearer {nest_token}"}
                               )
    assert sport_browse.status_code == 200
    assert sport_browse.json() == {"posts": []}