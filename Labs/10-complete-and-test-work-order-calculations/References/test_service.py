from service import overdue, total


def test_boundary():
    assert not overdue(24, 24)
    assert overdue(25, 24)


def test_cost():
    assert total([]) == 0
    assert total([{"status":"Completed","cost":900},
                  {"status":"Open","cost":400},
                  {"status":"Completed","cost":None},
                  {"status":"Completed"}]) == 900
