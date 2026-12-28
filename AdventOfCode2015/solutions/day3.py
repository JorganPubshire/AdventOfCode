from common.common import read_input, add_tuples, vectors

def part1(directions):
    visited = set()
    current = (0, 0)
    visited.add(current)
    for direction in directions:
        current = add_tuples(current, vectors[direction])
        visited.add(current)
    return len(visited)

def part2(directions):
    visited = set()
    current = (0, 0)
    robo_current = (0,0)
    visited.add(current)
    for i,direction in enumerate(directions):
        if i % 2 == 0:
            current = add_tuples(current, vectors[direction])
            visited.add(current)
        else:
            robo_current = add_tuples(robo_current, vectors[direction])
            visited.add(robo_current)
    return len(visited)

data = read_input(3)
print(f"Part 1: {part1(list(data[0]))}")
print(f"Part 2: {part2(list(data[0]))}")