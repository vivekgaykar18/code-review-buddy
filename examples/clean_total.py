def classroom_total(points):
    if not points:
        return 0
    total = 0
    for point in points:
        total += point
    return total
