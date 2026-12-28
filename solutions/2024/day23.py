class Node:
    def __init__(self, value):
        self.value = value
        self.neighbors = []

    def get_value(self):
        return self.value

    def add_neighbor(self, node):
        self.neighbors.append(node)

    def get_neighbors(self):
        return self.neighbors

    def __gt__(self, other):
        return self.value > other.value

    def __lt__(self, other):
        return self.value < other.value

    def __str__(self):
        return str(self.value)

    def __repr__(self):
        return str(self)

nodes = {}

def get_or_create(id):
    if id not in nodes:
        nodes[id] = Node(id)
    return nodes[id]

def link_nodes(node1, node2):
    node1.add_neighbor(node2)
    node2.add_neighbor(node1)

file = open("../input/day23.in", "r")
for line in file:
    ids = line.strip().split("-")
    link_nodes(get_or_create(ids[0]), get_or_create(ids[1]))
file.close()

triads = set()
t_triads = 0
for node in nodes.values():
    node_neighbors = node.get_neighbors()
    for neighbor in node_neighbors:
        if neighbor is node:
            continue
        next_neighbors = neighbor.get_neighbors()
        for next_neighbor in next_neighbors:
            if next_neighbor is node or next_neighbor is neighbor:
                continue
            if node in next_neighbor.get_neighbors():
                triads.add(tuple(sorted([node, neighbor, next_neighbor])))

for triad in triads:
    print(triad)
    if triad[0].value.startswith("t") or triad[1].value.startswith("t") or triad[2].value.startswith("t") :
        t_triads += 1
print(t_triads)