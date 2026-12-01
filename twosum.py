a=[2,4,6,8,10]
target = 10
p1 = 0
p2 = len(a) - 1

while p1 < p2:
    p = a[p1] + a[p2]

    if p == target:
        print(a[p1], a[p2])
        break

    elif p < target:
        # Increase left pointer
        p1+=1

    else:
        # Decrease right pointer
        p2-=1