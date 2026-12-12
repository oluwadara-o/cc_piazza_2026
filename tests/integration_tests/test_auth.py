from tests.integration_tests.scenarios import OLGA, NICK, MARY, all_four_register, all_four_login


def test_tc01_all_four_register(client, all_four_register):
    """Olga, Nick, Mary and Nestor register successfully"""
    all_reg = all_four_register
    for reg in all_reg:
        print(reg.json())
        assert reg.status_code == 201

    all_reg_json = (reg.json() for reg in all_reg)
    olga_username, nick_username, mary_username, nest_username = (_json["username"] for _json in all_reg_json)
    assert olga_username == OLGA["username"]
    assert nick_username == NICK["username"]
    assert mary_username == MARY["username"]
    assert nest_username == "nestor1"

def test_tc02_all_four_login(all_four_login):
    """All four users log in and receive tokens"""
    all_reg = all_four_login
    for reg in all_reg:
        assert reg.status_code == 200
        assert reg.json()["access_token"]