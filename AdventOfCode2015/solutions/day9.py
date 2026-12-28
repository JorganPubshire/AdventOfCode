from common.common import read_input, Graph, GraphNode
import re

def part1(data):
    graph = Graph()
    for line in data:
        match = re.fullmatch("(?P<id_1>.+) to (?P<id_2>.+) = (?P<distance>\d+)", line.strip())
        graph.bi_link_nodes(match.group("id_1"), match.group("id_2"), int(match.group("distance")))
    return min(graph.get_all_traversals().values())

def part2(data):
    graph = Graph()
    for line in data:
        match = re.fullmatch("(?P<id_1>.+) to (?P<id_2>.+) = (?P<distance>\d+)", line.strip())
        graph.bi_link_nodes(match.group("id_1"), match.group("id_2"), int(match.group("distance")))
    return max(graph.get_all_traversals().values())

data_in = read_input(9)
print(f"Part 1: {part1(data_in)}")
print(f"Part 2: {part2(data_in)}")