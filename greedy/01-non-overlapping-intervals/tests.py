from solution import erase_overlap_intervals

def test_examples():
    assert erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]]) == 1
    assert erase_overlap_intervals([[1,2],[1,2],[1,2]]) == 2
    assert erase_overlap_intervals([[1,2],[2,3]]) == 0

if __name__ == "__main__":
    test_examples()
    print("OK")
