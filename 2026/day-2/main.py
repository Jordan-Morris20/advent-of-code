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
# Add that single char to string 2, and remove from string 1
# repeat
# split and then calc_dist

example_1 = "rybryb"  # rrbbyy
example_2 = "vrvbvg"  # rvvvbg
example_3 = "groovyyoyo"
example_4 = "roygbvroygbvroygbv"

# Reorder the route by repeatedly choosing the best available next step
# 1. look at final character in output_string, if empty just take [0]
# 2. match to best
# 3. remove best from remaining_str, add to output_string


def reorder(input_string, output_string, remaining_string):
    while remaining_string:
        # Initial condition
        if output_string == "":
            output_string += input_string[0]
            remaining_string = input_string[1:]
            continue

        matching = {
            key: value
            for key, value in distance_map.items()
            if key[0] == output_string[-1]
        }
        feasable_set = {
            key: value for key, value in matching.items() if key[1] in remaining_string
        }
        best_dist = max(feasable_set.values())
        best_key = next(
            key for key, value in feasable_set.items() if value == best_dist
        )
        output_string += best_key[1]
        remaining_string = remaining_string.replace(best_key[1], "", 1)

    return output_string


def second_star(route):
    reordered_route = reorder("r" + route, "", "r" + route)
    distance = first_star(reordered_route[1:])
    return distance


# Checking part 2
assert second_star(example_1) == 32
assert second_star(example_2) == 33
assert second_star(example_3) == 55
assert second_star(example_4) == 103

second_star(final_route)
