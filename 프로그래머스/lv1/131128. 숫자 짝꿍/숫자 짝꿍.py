def solution(X, Y):
    res_arr = []
    
    for i in range(9,-1,-1):
        s = str(i)
        cnt = min(X.count(s),Y.count(s))
        res_arr.append(s*cnt)
    result = ''.join(res_arr)
    
    if not result:
        return '-1'
    if result[0] == '0':
        return '0'
    
    return result
