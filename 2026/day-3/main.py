from itertools import combinations
from pathlib import Path

# Go through each line and find the hashes, assigning them to a list of [int, int].
# with thier 2D position, with the origin at the top left, increasing right and down.
# Its ugly but ¯\_(ツ)_/¯
# Then go through and find the squares based on coordinates.


def find_coordinates(lines: list[str]) -> list[list[int]]:
    hash_coordinates: list[list[int]] = []

    for y, line in enumerate(lines):
        hashes = [x for x, c in enumerate(line) if c == "#"]
        hash_coordinates.extend([x, y] for x in hashes)
    return hash_coordinates


def find_grid_aligned_squares(
    coordinates: list[list[int]],
) -> set[tuple[tuple[int, int], ...]]:
    points = {(x, y) for x, y in coordinates}
    squares = set()

    for x1, y1 in points:
        for x2, y2 in points:
            if x2 <= x1 or y2 <= y1 or x2 - x1 != y2 - y1:
                continue
            if (x2, y1) in points and (x1, y2) in points:
                squares.add(tuple(sorted(((x1, y1), (x2, y1), (x1, y2), (x2, y2)))))

    return squares


def find_squares(coordinates: list[list[int]]) -> set[tuple[tuple[int, int], ...]]:
    points = {(x, y) for x, y in coordinates}
    squares = set()

    for (x1, y1), (x2, y2) in combinations(points, 2):
        dx, dy = x2 - x1, y2 - y1
        for rotated_dx, rotated_dy in ((-dy, dx), (dy, -dx)):
            third = (x1 + rotated_dx, y1 + rotated_dy)
            fourth = (x2 + rotated_dx, y2 + rotated_dy)
            if third in points and fourth in points:
                squares.add(tuple(sorted(((x1, y1), (x2, y2), third, fourth))))

    return squares


def validate_examples(examples_dir: Path) -> None:
    example_files = sorted(path for path in examples_dir.iterdir() if path.is_file())
    if not example_files:
        raise FileNotFoundError(f"No example files found in {examples_dir}")

    for example_file in example_files:
        expected = int(example_file.name.split("_sq", maxsplit=1)[0])
        lines = example_file.read_text().splitlines()
        coordinates = find_coordinates(lines)
        if "_sq_r_" in example_file.name:
            actual = len(find_squares(coordinates))
            square_type = "all"
        else:
            actual = len(find_grid_aligned_squares(coordinates))
            square_type = "grid-aligned"
        if actual != expected:
            raise AssertionError(
                f"{example_file.name}: expected {expected} {square_type} squares, "
                f"found {actual}"
            )

    print(f"Validated {len(example_files)} example files.")


examples_dir = Path(__file__).parent / "examples"
validate_examples(examples_dir)

with open("day_3.txt") as f:
    lines: list[str] = f.read().splitlines()

    count = len(find_squares(find_coordinates(lines)))
    print(count)
