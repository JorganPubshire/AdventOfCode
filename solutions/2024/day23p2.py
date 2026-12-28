class Node:
    def __init__(self, value):
        self.value = value
        self.neighbors = []
        self.cluster = None

    def get_value(self):
        return self.value

    def add_neighbor(self, node):
        self.neighbors.append(node)

    def get_neighbors(self):
        return self.neighbors

    def set_cluster(self, cluster):
        self.cluster = cluster

    def get_cluster(self):
        return self.cluster

    def __gt__(self, other):
        return self.value > other.value

    def __lt__(self, other):
        return self.value < other.value

    def __str__(self):
        return str(self.value)

    def __repr__(self):
        return str(self)


class Cluster:
    def __init__(self, start_node):
        self.nodes = {start_node}
        start_node.set_cluster(self)
        for neighbor in start_node.neighbors:
            self.add_node(neighbor)

    def add_node(self, node):
        if node not in self.nodes:
            all_neighbors = True
            for test_node in self.nodes:
                if test_node not in node.neighbors:
                    all_neighbors = False
                    break
            if all_neighbors:
                node.set_cluster(self)
                self.nodes.add(node)
                for neighbor in node.neighbors:
                    self.add_node(neighbor)

    def has_node(self, node):
        return node in self.nodes

    def get_size(self):
        return len(self.nodes)

    def get_password(self):
        return ",".join(sorted(nodes))

    def __gt__(self, other):
        return self.get_size() > other.get_size()


nodes = {}
clusters = []

def get_or_create(id):
    if id not in nodes:
        nodes[id] = Node(id)
    return nodes[id]


def link_nodes(node1, node2):
    node1.add_neighbor(node2)
    node2.add_neighbor(node1)


file = open("../input/day23mini.in", "r")
for line in file:
    ids = line.strip().split("-")
    link_nodes(get_or_create(ids[0]), get_or_create(ids[1]))
    print(f"{ids[0]} {ids[1]}")
file.close()

for node in nodes.values():
    if not node.get_cluster():
        cluster = Cluster(node)
        clusters.append(cluster)

biggest_cluster = clusters[0]
for cluster in clusters:
    if cluster > biggest_cluster:
        biggest_cluster = cluster
print(biggest_cluster.get_password())