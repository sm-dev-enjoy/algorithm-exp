from collections import Counter

def solution(array):
    counts = {}
    for x in array:
        counts[x] = counts.get(x,0) + 1
    max_cnt = max(counts.values())
    key = [k for k,v in counts.items() if v == max_cnt]
    
    return -1 if len(key) > 1 else key[0]
