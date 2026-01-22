from typing import List

def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    removals = 0
    current_end = intervals[0][1]
    for start, end in intervals[1:]:
        if start < current_end:
            removals += 1
        else:
            current_end = end
    return removals
