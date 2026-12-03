# order = "roygbv"

with open("day_2.txt") as f:
    lines: list[str] = f.read().splitlines()
    final_route: str = lines[0]

example_1 = "roygbv"
example_2 = "vbgyor"
example_3 = "vvvvvv"

distance_map: dict[str, int] = {
    "ro": 1,
    "ry": 2,
    "rg": 3,
    "rb": 4,
    "rv": 5,
    "rr": 6,
    "oy": 1,
    "og": 2,
    "ob": 3,
    "ov": 4,
    "or": 5,
    "oo": 6,
    "yg": 1,
    "yb": 2,
    "yv": 3,
    "yr": 4,
    "yo": 5,
    "yy": 6,
    "gb": 1,
    "gv": 2,
    "gr": 3,
    "go": 4,
    "gy": 5,
    "gg": 6,
    "bv": 1,
    "br": 2,
    "bo": 3,
    "by": 4,
    "bg": 5,
    "bb": 6,
    "vr": 1,
    "vo": 2,
    "vy": 3,
    "vg": 4,
    "vb": 5,
    "vv": 6,
}

route = "r" + final_route

tuples: list[str] = [route[i] + route[i + 1] for i in range(len(route) - 1)]

# string_to_dist = [dist for ]

string_to_dist = []
total_dist: int = 0
for i in tuples:
    # string_to_dist.append(distance_map.get(i))
    total_dist = total_dist + distance_map[i]

# longest rearanging
# We need to eagerly pick the biggest distance remaining
