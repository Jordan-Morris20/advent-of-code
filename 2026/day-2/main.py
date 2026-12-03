with open("day_2.txt") as f:
    lines: list[str] = f.read().splitlines()
    final_route: str = lines[0]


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

# Common functions
# ================


def split(route_str: str):
    add_start: str = "r" + route_str
    singles: list[str] = [add_start[i] for i in range(len(add_start))]
    return singles


def calc_dist(tuples):
    total_dist: int = 0
    for i in tuples:
        total_dist = total_dist + distance_map[i]
    return total_dist


# =============================================================================
# Part 1
# =============================================================================


def basic_tuple(split_str):
    tuples = [split_str[i] + split_str[i + 1] for i in range(len(split_str) - 1)]
    return tuples


def first_star(route_str):
    return calc_dist(basic_tuple(split(route_str)))


example_1 = "roygbv"
example_2 = "vbgyor"
example_3 = "vvvvvv"

# Checking part 1
assert first_star(example_1) == 11
assert first_star(example_2) == 30
assert first_star(example_3) == 35
assert first_star(final_route) == 3895


# =============================================================================
# Part 2
# =============================================================================

# longest rearanging
# We need to eagerly pick the biggest distance remaining
# Start at position 1, and search for the corresponding max distance available
# Add that single str to list 2, and pop from list 1
# repeat

example_1 = "rybryb"  # rvvvbg
example_2 = "vrvbvg"
example_3 = "groovyyoyo"
example_4 = "roygbvroygbvroygbv"

input_string = example_1
for i in input_string:
    matching = {key: value for key, value in distance_map.items() if key[0] == i}

# Checking part 2
assert second_star(example_1) == 32
assert second_star(example_2) == 33
assert second_star(example_3) == 55
assert second_star(example_4) == 103
