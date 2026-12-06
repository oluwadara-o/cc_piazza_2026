from tests_assessed.test_auth import all_four_login, all_four_register
from tests_assessed.test_create_post import add_tech_posts

def test_single_post_get(client_db, add_tech_posts, all_four_login):
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    mary_post_id = mary_post_r.json()['post_id']
    get_mary_post = client.get(f"post/{mary_post_id}",
                             headers={"Authorization": f"Bearer {olga_token}"}
                             )
    assert get_mary_post.status_code == 200


def test_topic_logic(client_db, add_tech_posts, all_four_login):
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    mary_post_id = mary_post_r.json()['post_id']
    nick_post_id = nick_post_r.json()['post_id']

    nick_react = client.post(f"post/{mary_post_id}/reaction",
                             headers={"Authorization": f"Bearer {nick_token}"},
                       json={"value": "like"}
                             )
    print(nick_react.status_code)
    olga_react = client.post(f"post/{mary_post_id}/reaction",
                            headers={"Authorization": f"Bearer {olga_token}"},
                            json={"value": "like"}
                            )
    print(olga_react.status_code)
    tech_browse = client.get("topics/tech/most-active",
                             headers={"Authorization": f"Bearer {olga_token}"}
                             )
    assert tech_browse.status_code == 200
    tech_browse_json = tech_browse.json()
    print(tech_browse_json)
    assert tech_browse_json["posts"][0]["post_id"] == mary_post_id

    print(tech_browse.json())