from solution import can_jump

def test_examples():
    assert can_jump([2,3,1,1,4]) is True
    assert can_jump([3,2,1,0,4]) is False

if __name__ == "__main__":
    test_examples()
    print("OK")
