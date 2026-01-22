from solution import lemonade_change

def test_examples():
    assert lemonade_change([5,5,5,10,20]) is True
    assert lemonade_change([5,5,10,10,20]) is False

if __name__ == "__main__":
    test_examples()
    print("OK")
