from common.common import read_input, Graph, GraphNode
import re

def parse_line(string):
   match = re.fullmatch("(?P<name1>.+) would (?P<mod>gain|lose) (?P<amount>\d+) happiness units by sitting next to (?P<name2>.+).", string.strip())
   return match.groupdict()

def part1(data):
    graph = Graph()
    for line in data:
        values = parse_line(line)
        amount = int(values["amount"])
        if values['mod'] == 'lose':
            amount *= -1
        graph.uni_link_nodes(values['name1'], values['name2'], amount)
    return max(graph.get_all_traversals(True, True).values())

def part2(data):
    graph = Graph()
    for line in data:
        values = parse_line(line)
        amount = int(values["amount"])
        if values['mod'] == 'lose':
            amount *= -1
        graph.uni_link_nodes(values['name1'], values['name2'], amount)
        graph.bi_link_nodes(values['name1'], "Parker", 0)
    return max(graph.get_all_traversals(True, True).values())


data_in = read_input(13)
print(f"Part 1: {part1(data_in)}")
print(f"Part 2: {part2(data_in)}")