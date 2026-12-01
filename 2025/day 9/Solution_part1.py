import os

def solve():
    if not os.path.exists('input.txt'):
        return

    points = []
    f = open('input.txt', 'r')
    for line in f:
        line = line.strip()
        if line:
            parts = line.split(',')
            x = int(parts[0])
            y = int(parts[1])
            points.append((x, y))
    f.close()

    max_area = 0

    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            p1 = points[i]
            p2 = points[j]
            
            width = abs(p1[0] - p2[0]) + 1
            height = abs(p1[1] - p2[1]) + 1
            
            area = width * height
            
            if area > max_area:
                max_area = area
    print(max_area)
    print("Drück Enter")

solve()
input()