"""
TC01	Olga, Nick, Mary and Nestor register successfully
TC02	All four users log in and receive tokens
"""
from tests.tests_assessed.scenarios import OLGA, NICK, MARY, all_four_register, all_four_login


def test_tc01(client, all_four_register):
    all_reg = all_four_register
    for reg in all_reg:
        print(reg.json())
        assert reg.status_code == 201

    all_reg_json = (reg.json() for reg in all_reg)
    olga_username, nick_username, mary_username, nest_username = (_json["username"] for _json in all_reg_json)
    print(all_reg_json)
    print(olga_username, nick_username, mary_username, nest_username)
    assert olga_username == OLGA["username"]
    assert nick_username == NICK["username"]
    assert mary_username == MARY["username"]
    assert nest_username == "nestor1"

def test_tc02(all_four_login):
    all_reg = all_four_login
    for reg in all_reg:
        print(reg.json())
        assert reg.status_code == 200
        print(reg.json())
        # TODO check token exists