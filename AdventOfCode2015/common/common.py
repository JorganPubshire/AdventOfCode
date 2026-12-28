import re
from itertools import permutations

vectors = {"<": (0, -1), "^": (-1, 0), ">": (0, 1), "v": (1, 0)}
diag_vectors = {"<^": (-1, -1), "^>": (-1, 1), ">v": (1, 1), "v<": (1, -1)}

def read_input(day, suffix=""):
    return open(f"../input/day{day}{suffix}.txt").readlines()

def add_tuples(t1, t2):
    if len(t1) != len(t2):
        return None
    result = []
    for i in range(len(t1)):
        result.append(t1[i] + t2[i])
    return tuple(result)

def multiply_tuples(t1, t2):
    if len(t1) != len(t2):
        return None
    result = []
    for i in range(len(t1)):
        result.append(t1[i] * t2[i])
    return tuple(result)

def scale_tuple(t, s):
    result = []
    for i in range(len(t)):
        result.append(t[i]*s)
    return tuple(result)


def get_neighbors(cell, board, check_value=None, include_diagonals=False):
    neighbors = {}
    for dir in vectors:
        vec = vectors[dir]
        test_cell = add_tuples(vec, cell)
        if 0 <= test_cell[0] < len(board) and 0 <= test_cell[1] < len(board[0]):
            if check_value is None or board[test_cell[0]][test_cell[1]] == check_value:
                neighbors[dir] = test_cell
    if include_diagonals:
        for dir in diag_vectors:
            vec = diag_vectors[dir]
            test_cell = add_tuples(vec, cell)
            if 0 <= test_cell[0] < len(board) and 0 <= test_cell[1] < len(board[0]):
                if check_value is None or board[test_cell[0]][test_cell[1]] == check_value:
                    neighbors[dir] = test_cell
    return neighbors

class GraphNode:
    def __init__(self, id, graph):
        self.graph = graph
        self.id = id
        self.edges = {}

    def add_neighbor(self, neighbor, value):
        if neighbor.id not in self.edges:
            self.edges[neighbor.id] = value

    def get_neighbors(self):
        return enumerate(self.edges)

    def get_neighbor(self, neighbor_id):
        if neighbor_id in self.edges:
            return self.edges[neighbor_id]
        return None

class Graph:
    def __init__(self):
        self.nodes = {}

    def get_or_create(self, node_id):
        if node_id not in self.nodes:
            self.nodes[node_id] = GraphNode(node_id, self)
        return self.nodes[node_id]

    def bi_link_nodes(self, node1_id, node2_id, value):
        node1 = self.get_or_create(node1_id)
        node2 = self.get_or_create(node2_id)
        node1.add_neighbor(node2, value)
        node2.add_neighbor(node1, value)

    def uni_link_nodes(self, node1_id, node2_id, value):
        node1 = self.get_or_create(node1_id)
        node2 = self.get_or_create(node2_id)
        node1.add_neighbor(node2, value)

    def get_node_ids(self):
        return list(self.nodes)

    def get_all_traversals(self, circular=False, bi_directional=False):
        distances = {}
        for perm in list(permutations(self.get_node_ids())):
            dist = 0
            prev = perm[-1]
            for i, cur in enumerate(perm):
                if i == 0 and not circular:
                    prev = cur
                    continue
                node = self.get_or_create(prev)
                dist += node.get_neighbor(cur)
                if bi_directional:
                    dist += self.get_or_create(cur).get_neighbor(prev)
                prev = cur
            distances[perm] = dist
        return distances

def extract_nums(string):
    match = re.findall("-?\d+", string)
    return list(map(int, match))