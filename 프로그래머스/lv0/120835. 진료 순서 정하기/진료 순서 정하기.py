def solution(emergency):
    result = []
    
    larger = sorted(emergency,reverse=True)
    
    for e in emergency:
        result.append(larger.index(e)+1)
    
    return result
