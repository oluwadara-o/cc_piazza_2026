"""
TC12	Nick and Olga each add at least two comments to Mary’s post
TC13	Browsing returns the correct reaction counts and comments
"""
from test_auth import all_four_login, all_four_register
from test_create_post import add_tech_posts


def test_tc12(client_db, add_tech_posts, all_four_login):
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    mary_post_id = mary_post_r.json()['post_id']

    nick_comment_1= client.post(f"piazza_posts/post/{mary_post_id}/comment",
                             headers={"Authorization": f"Bearer {nick_token}"},
                       json={"comment_text": "What an interesting read! Do you have any additonal references"}
                             )
    olga_comment_1 = client.post(f"piazza_posts/post/{mary_post_id}/comment",
                                 headers={"Authorization": f"Bearer {olga_token}"},
                                 json={"comment_text": "Another great article!"}
                                 )
    olga_comment_2 = client.post(f"piazza_posts/post/{mary_post_id}/comment",
                            headers={"Authorization": f"Bearer {olga_token}"},
                            json={"comment_text": "The author has linked posts in profile"}
                            )
    nick_comment_2 = client.post(f"piazza_posts/post/{mary_post_id}/comment",
                                 headers={"Authorization": f"Bearer {nick_token}"},
                                 json={"comment_text": "Thanks Olga!"}
                                 )
    assert nick_comment_1.status_code == 200
    assert olga_comment_1.status_code == 200
    assert olga_comment_2.status_code == 200
    assert nick_comment_2.status_code == 200

    tech_browse = client.get("piazza_posts/post/topic/tech",
                              headers={"Authorization": f"Bearer {olga_token}"}
                              )
    print(tech_browse)
    print(tech_browse.status_code)
    print(tech_browse.text)
    print(tech_browse.json())
    assert False

