import math

JUSTIFY_LENGTH = 19

def main():
    print("This prints distances of torus knots")
    max_distance = 0
    count = 1
    for a in range(5, 100):
        for b in range(4, a):
            for c in range(3, b):
                for d in range(2, c):
                    if math.gcd(a,b) * math.gcd(c,d) == 1:
                        count += 1
                        distance = weak_conjecture_distance((a, b), (c, d), log_result=True)
                        if distance > max_distance:
                            max_distance = distance
                        #     weak_conjecture_distance((a, b), (c, d), log_result=True)
    print("Total knots checked:", count)
    print("Largest genus found:", max_distance)


def braid_equal(knot_a, knot_b):
    return (
        knot_a[0] == knot_b[0] or
        knot_a[0] == knot_b[1] or
        knot_a[1] == knot_b[0] or
        knot_a[1] == knot_b[1]
    )

def flip_knot(knot):
    return (knot[1], knot[0])

def same_braid_distance(knot_a, knot_b, log_result=False):
    """
    Finds the distance between two torus knots (x, a) and (x, b)
    """
    if not braid_equal(knot_a, knot_b):
        return -1

    x = None
    a = None
    b = None
    for value in knot_a:
        if value in knot_b:
            x = value
        else:
            a = value
    for value in knot_b:
        if value not in knot_a:
            b = value

    distance = int(((x-1) / 2) * abs(b-a))

    if log_result:
        print(f"{knot_a} to {knot_b}:".rjust(JUSTIFY_LENGTH), distance)

    return distance

def optimal_distance(knot_a, knot_b, log_result=False):
    distance = abs(genus(knot_a) - genus(knot_b))
    if log_result:
        print(f"{knot_a} to {knot_b}:".rjust(JUSTIFY_LENGTH), distance)

    
def genus(knot):
    return int((knot[0] - 1) * (knot[1] - 1)/2)

def weak_conjecture_distance(knot_a, knot_b, log_result=False):
    """
    Connects two knots (a,b), (c,d) that meet
    a >= b >= c >= d

    The larger knot must be listed first (for now)
    """
    a, b = knot_a
    c, d = knot_b
    if (a < b or b < c or c < d):
        return -1

    total_distance = 0
    total_distance += same_braid_distance((a,b), (b-1,b))
    i = 1
    while i < (b-c):
        total_distance += same_braid_distance((b-i, b-i+1), (b-i-1, b-i))
        i += 1
    total_distance += same_braid_distance((c, c+1), (c, d))
    if log_result:
        print(f"{knot_a} to {knot_b}:".rjust(JUSTIFY_LENGTH), total_distance)
    return total_distance



main()