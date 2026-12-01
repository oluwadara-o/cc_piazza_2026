"TC07	Tech browsing returns three posts with no initial reactions or comments"
from datetime import datetime, timedelta

from test_auth import all_four_login, all_four_register
from test_create_post import add_tech_posts

def test_tc07(client_db, add_tech_posts, all_four_login):
    client, db_gen_func = client_db
    olga_post_r, nick_post_r, mary_post_r = add_tech_posts
    olga_token, nick_token, mary_token, nest_token = [login.json()["access_token"] for login in all_four_login]
    tech_browse = client.get("piazza_posts/post?topic=tech",
                              headers={"Authorization": f"Bearer {olga_token}"}
                              )

    print(tech_browse)
    print(tech_browse.status_code)
    print(tech_browse.text)
    print(tech_browse.json())

    assert tech_browse.status_code == 200
    assert len(tech_browse.json()) == 3

    # Additonal post and test
    client.post("piazza_posts/post",
                              headers={"Authorization": f"Bearer {mary_token}"},
                              json={"title": "Counter Variance Philosophy",
                                     "body": "Latin Latin Latin",
                                     "topics": ["Physics"],
                                     "expires_at": datetime.strftime(datetime.now() - timedelta(hours=24), "%Y-%m-%d %H:%M:%S"),
                                     }
                              )
    client.post("piazza_posts/post",
                headers={"Authorization": f"Bearer {mary_token}"},
                json={"title": "Neutrino Collision Filtering at LHC",
                      "body": "Latin Latin Latin",
                      "topics": ["Tech", "Physics"],
                      "expires_at": datetime.strftime(datetime.now() - timedelta(hours=1), "%Y-%m-%d %H:%M:%S"),
                      }
                )
    tech_browse = client.get("piazza_posts/post?topic=tech&status=Live",
                             headers={"Authorization": f"Bearer {olga_token}"}
                             )
    assert len(tech_browse.json()) == 3