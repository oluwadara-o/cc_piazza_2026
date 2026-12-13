"""
TC12	Nick and Olga each add at least two comments to Mary’s post
TC13	Browsing returns the correct reaction counts and comments
"""
import database.models as models
from .scenarios import all_four_register, all_four_login, add_tech_posts, add_comments_to_tech_post, OLGA


def test_tc12_add_comments(client_db, add_comments_to_tech_post, all_four_login):
    """Nick and Olga each add at least two comments to Mary’s post"""
    client, db_gen_func = client_db
    nick_comment_1, olga_comment_1, olga_comment_2, nick_comment_2 = add_comments_to_tech_post

    assert nick_comment_1.status_code == 201
    assert olga_comment_1.status_code == 201
    assert olga_comment_2.status_code == 201
    assert nick_comment_2.status_code == 201

    assert nick_comment_1.json()["comment_text"] == "What an interesting read! Do you have any additional references"
    assert olga_comment_1.json()["comment_text"] == "Another great article!"
    assert olga_comment_2.json()["comment_text"] == "The author has linked posts in profile"
    assert nick_comment_2.json()["comment_text"] == "Thanks Olga!"

    # Check one of the comments is in the database
    db = next(db_gen_func())

    olga_comment_2_db_query = (db.query(models.Comment)
                         .filter(models.Comment.comment_text == "The author has linked posts in profile"))
    assert olga_comment_2_db_query.count() == 1
    assert olga_comment_2_db_query.first().username == OLGA["username"]

def test_tc16_add_comment_to_live_post(client, add_comments_to_health_post, all_four_login):
    """	Mary comments on Nestor’s live Health post"""
    mary_comment_1 = add_comments_to_health_post

    print(mary_comment_1.text)
    assert mary_comment_1.status_code == 201
    print(mary_comment_1.json())

    assert mary_comment_1.json()["comment_text"] == "Hello would you be interested in a PhD project on AstroDentistry?"


def test_empty_comments_denied(client, add_sports_post, all_four_login):
    """Attempt empty comments on Sports post"""
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    olga_comment_1 = client.post(f"post/{1}/comment",
                                 headers={"Authorization": f"Bearer {olga_token}"},
                                 json={"body": ""}
                             )

    print(olga_comment_1.text)
    assert olga_comment_1.status_code == 422
