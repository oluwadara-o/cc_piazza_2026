"TC07	Tech browsing returns three posts with no initial reactions or comments"
from datetime import datetime, timedelta

from freezegun import freeze_time

from .scenarios import  MARY, NICK, OLGA, NESTOR, mary_post, nick_post, olga_post, nestor_post


def test_tc07_initial_tech_browsing(client_db, add_tech_posts, all_four_login):
    """Tech browsing returns three posts with no initial reactions or comments"""
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    tech_browse = client.get("post?topic=tech",
                              headers={"Authorization": f"Bearer {olga_token}"}
                              )
    assert tech_browse.status_code == 200
    assert len(tech_browse.json()["posts"]) == 3
    for post in tech_browse.json()["posts"]:
        assert post["comments"] == []
        assert post["like_count"] == 0
        assert post["dislike_count"] == 0

def test_topic_filtering(client_db, add_tech_posts, all_four_login):
    """Tech browsing returns three posts with no initial reactions or comments"""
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

def test_tc13_correct_reaction_counts(client, all_four_login, add_comments_to_tech_post, add_reactions_to_tech_post):
    """
    Browsing returns the correct reaction counts and comments
    """
    # client, db_gen_func = client_db
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    nick_comment_1, olga_comment_1, olga_comment_2, nick_comment_2 = add_comments_to_tech_post

    browse = client.get("post", headers={"Authorization": f"Bearer {olga_token}"})
    posts = browse.json()['posts']
    # Assuming ordering- if this changes we'd filter posts by username
    olga_post = posts[0]
    nick_post = posts[1]
    mary_post = posts[2]

    assert olga_post["like_count"] ==0
    assert len(olga_post["comments"]) == 0
    assert nick_post["like_count"] == 1
    assert nick_post["dislike_count"] == 0
    assert len(nick_post["comments"]) == 0
    assert mary_post["like_count"] == 2
    assert mary_post["dislike_count"] == 1
    assert len(mary_post["comments"]) == 4


def test_tc14_add_health_post(client, add_tech_posts, add_health_post, all_four_login):
    """Nestor creates a Health post"""
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    nest_post_r = add_health_post
    #
    assert nest_post_r.status_code == 201
    print(nest_post_r)
    health_browse = client.get("post?topic=Health",
                             headers={"Authorization": f"Bearer {nest_token}"}
                             )
    print(health_browse.text)
    assert health_browse.status_code == 200
    assert len(health_browse.json()['posts']) == 1
    nestor_browse_post = health_browse.json()['posts'][0]
    print(nestor_browse_post)
    assert nestor_browse_post['title'] == nestor_post['title']
    assert nestor_browse_post['body'] == nestor_post['body']


def test_tc20_most_active_post(client, all_four_login, add_tech_posts, add_comments_to_health_post,
                add_comments_to_tech_post, add_reactions_to_tech_post
              ):
    """Mary’s post is the most-active Tech post while the relevant Tech posts remain live"""
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]

    tech_browse = client.get("topics/tech/most-active",
                             headers={"Authorization": f"Bearer {olga_token}"}
                             )
    assert tech_browse.status_code == 200
    print(tech_browse.json())
    assert tech_browse.json()['posts'][0]['author'] == MARY['username']