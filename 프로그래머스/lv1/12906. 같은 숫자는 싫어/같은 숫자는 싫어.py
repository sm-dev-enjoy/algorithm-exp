def solution(arr):
    stk = []
    
    for a in arr:
        if not stk or stk[-1] != a:
            stk.append(a)
    return stk
