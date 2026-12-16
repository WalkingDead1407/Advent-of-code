
import re
import sys
from collections import deque

INPUT_FILE = "input.txt"
EXPANSIONS = 8
ROOM_SIZE = 19


def parse_input(filename):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    rooms = {}

    pattern = re.compile(
        r'Room "(.+?)":\s*\n(.*?)\n\s*\n(.*?)'
        r'(?=\n\s*\n\s*Room "| \Z|\Z)',
        re.S
    )

    for match in pattern.finditer(content):
        name, recursive_text, mundane_text = match.groups()

        recursive = [
            line.strip()
            for line in recursive_text.splitlines()
            if line.strip()
        ]

        mundane = [
            line.strip()
            for line in mundane_text.splitlines()
            if line.strip()
        ]

        if len(recursive) == ROOM_SIZE and len(mundane) == ROOM_SIZE:
            rooms[name] = (recursive, mundane)

    if "T" not in rooms:
        raise ValueError("Room T not found in input.txt")

    for name, (recursive, mundane) in rooms.items():
        if any(len(row) != ROOM_SIZE for row in recursive + mundane):
            raise ValueError(f"Invalid row width in room {name}")

    return rooms


def make_solver(rooms):
    recursive = {k: v[0] for k, v in rooms.items()}
    mundane = {k: v[1] for k, v in rooms.items()}

    # Number of cells along one side of the final maze.
    side = ROOM_SIZE ** (EXPANSIONS + 2)

    def recursive_room_at(row, col):
        """
        Return the room occupying (row, col) after all
        recursive expansions, without constructing the map.
        """
        digits = []
        for _ in range(EXPANSIONS + 1):
            digits.append((row % ROOM_SIZE, col % ROOM_SIZE))
            row //= ROOM_SIZE
            col //= ROOM_SIZE

        room = "T"

        for r, c in reversed(digits):
            room = recursive[room][r][c]

        return room

    def is_open(y, x):
        room_y, local_y = divmod(y, ROOM_SIZE)
        room_x, local_x = divmod(x, ROOM_SIZE)

        room = recursive_room_at(room_y, room_x)

        return mundane[room][local_y][local_x] == "."

    return side, is_open


def solve():
    rooms = parse_input(INPUT_FILE)
    side, is_open = make_solver(rooms)

    print(f"Rooms loaded: {len(rooms)}")
    print(f"Final maze dimensions: {side} x {side}")
    print("Starting BFS...")

    # Encode a coordinate as one integer to reduce queue overhead.
    def encode(y, x):
        return y * side + x

    # All open cells in the leftmost column are starting positions.
    queue = deque()
    visited = set()

    for y in range(side):
        if is_open(y, 0):
            p = encode(y, 0)
            queue.append((p, 0))
            visited.add(p)

    if not queue:
        raise RuntimeError("No open starting cells found.")

    processed = 0

    while queue:
        p, distance = queue.popleft()
        y, x = divmod(p, side)

        if x == side - 1:
            print(f"\nShortest path: {distance}")
            return distance

        for ny, nx in (
            (y - 1, x),
            (y + 1, x),
            (y, x - 1),
            (y, x + 1),
        ):
            if not (0 <= ny < side and 0 <= nx < side):
                continue

            np = encode(ny, nx)

            if np in visited:
                continue

            if is_open(ny, nx):
                visited.add(np)
                queue.append((np, distance + 1))

        processed += 1

        if processed % 1_000_000 == 0:
            print(
                f"Processed: {processed:,} | "
                f"Visited: {len(visited):,} | "
                f"Distance: {distance:,}",
                flush=True
            )

    print("No path found.")
    return None


if __name__ == "__main__":
    try:
        solve()
    except KeyboardInterrupt:
        print("\nInterrupted.")
        sys.exit(1)
