from shop.checkout import total

def test_total():
    assert total([10, 5]) == 16.2
