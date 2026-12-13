def solution(dots):
    def slope(p1,p2):
        return (p1[1]-p2[1])/(p1[0]-p2[0])
    pairs = [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
    
    for (a,b),(c,d) in pairs:
        if slope(dots[a],dots[b]) == slope(dots[c],dots[d]):
            return 1
    return 0
