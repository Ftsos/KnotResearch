import math
MAX_KNOT_SIZE = 200

def main():
    # a > c, b > d
    for a in range(2, MAX_KNOT_SIZE):
        for b in range(2, a):
            if math.gcd(a, b) != 1:
                continue
            for c in range(b+1, a):
                for d in range(2, min(b, c)):
                    if math.gcd(c, d) != 1:
                        continue
                    check_path((a,b), (c,d))
                    # print(f"({a}, {b}), ({c}, {d})")

def check_path(knot_1, knot_2):
    a, b = knot_1
    c, d = knot_2

    # Fine with no steps in between
    if math.gcd(a, d) == 1 or math.gcd(b, c) == 1:
        return

    for p in range(c, a):
        # Check for single step
        if math.gcd(p, b) == 1 and math.gcd(p, d) == 1:
            return

    for p in range(d, b):
        # Check for single step
        if math.gcd(p, a) == 1 and math.gcd(p, c) == 1:
            return
    
    for p in range(c, a):
        # Check for double step
        if ((a-c) > 1 or (b-d) > 1) and math.gcd(p, b) == 1:
            for p2 in range(d, b):
                if math.gcd(p, p2) == 1 and math.gcd(p2, c) == 1:
                   print(f"({a}, {b}), ({c}, {d}): found p: {p} and p2: {p2}")
                   return
    
    for p in range(d, b):
        # Check for double step
        if ((a-c) > 1 or (b-d) > 1) and math.gcd(p, a) == 1:
            for p2 in range(c, a):
                if math.gcd(p, p2) == 1 and math.gcd(p2, d) == 1:
                   print(f"({a}, {b}), ({c}, {d}): found p: {p} and p2: {p2}")
                   return
    
    # if (a-c) > 1 or (b-d) > 1:
    #     print(f"({a}, {b}), ({c}, {d}): fails with at most two values")


main()