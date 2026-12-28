from common.common import Solution
import math
import string
import random

class Node:
    x_pos = None
    y_pos = None
    z_pos = None
    circuit = None
    
    def __init__(self, x_pos, y_pos, z_pos):
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.z_pos = z_pos
        
    def get_x_pos(self):
        return self.x_pos
    def get_y_pos(self):
        return self.y_pos
    def get_z_pos(self):
        return self.z_pos
    def get_circuit(self):
        return self.circuit
    def set_circuit(self, circuit):
        self.circuit = circuit
        
    def distance_to(self, other_node):
        return math.sqrt(math.pow(self.x_pos-other_node.get_x_pos(), 2) + math.pow(self.y_pos-other_node.get_y_pos(), 2) +math.pow(self.z_pos-other_node.get_z_pos(), 2))
    
    def __str__(self):
        return f"{(self.x_pos, self.y_pos, self.z_pos)}"
    def __repr__(self):
        return f"{(self.x_pos, self.y_pos, self.z_pos)}@{str(self.circuit)}"

class Circuit:
    nodes = None
    id = None
    
    def __init__(self, nodes):
        self.nodes = nodes
        for node in self.nodes:
            node.set_circuit(self)
        self.id = Circuit.generate_id(5)

    @staticmethod
    def generate_id(length):
        # Combine lowercase letters, uppercase letters, and digits
        characters = string.ascii_letters + string.digits
        # Randomly choose characters for the specified length and join them
        random_string = ''.join(random.choices(characters, k=length))
        return random_string
    
    def size(self):
        return len(self.nodes)
    
    def add_node(self, node):
        self.nodes.append(node)
        node.set_circuit(self)
    
    def merge_to(self, other_circuit):
        for node in self.nodes:
            other_circuit.add_node(node)
        self.nodes = []
        
    def __lt__(self, other):
        if self.size() == other.size():
            return self.id < other.id
        return self.size() < other.size()
    
    def __str__(self):
        return f"{{id:{self.id}, size:{self.size()}}}"
    
    def __repr__(self):
        return f"{{id:{self.id}, size:{self.size()}, nodes:{self.nodes}}}"

class JunctionNetwork:
    available_connections = None
    circuits = None
    total_nodes = None
    
    def __init__(self, nodes):
        self.available_connections = {}
        self.circuits = []
        self.total_nodes = len(nodes)
        self.ingest_nodes(nodes)
    
    def ingest_nodes(self, nodes):
        for i, node in enumerate(nodes):
            for other_node in nodes[i+1:]:
                node_distance = node.distance_to(other_node)
                self.available_connections[node_distance] = [node, other_node]
    
    def connect_closest_nodes(self, total_connections=1):
        connections = []
        while len(connections) < total_connections:
            shortest_distance = min(self.available_connections.keys())
            nodes = self.available_connections.pop(shortest_distance)
            # print(f"*******{shortest_distance} -> {nodes}")
            if nodes[0].circuit == nodes[1].circuit and nodes[0].circuit:
                pass
            elif nodes[0].circuit and nodes[1].circuit:
                cur_circuits = [node.get_circuit() for node in nodes]
                min(cur_circuits).merge_to(max(cur_circuits))
                self.circuits.remove(min(cur_circuits))
            elif nodes[0].circuit:
                nodes[0].circuit.add_node(nodes[1])
            elif nodes[1].circuit:
                nodes[1].circuit.add_node(nodes[0])
            else:
                self.circuits.append(Circuit(nodes))
            connections.append((nodes[0], nodes[1]))
            # print(f"Connected {nodes[0]} to {nodes[1]}")
            # for circuit in sorted(self.circuits):
                # print(f"There is a circuit containing {circuit.size()} nodes")
        return connections
    
    def get_largest_circuits(self, count=1):
        self.circuits.sort()
        return self.circuits[-count:]
    
    def validate_complete_network(self):
        return len(self.circuits) == 1 and self.circuits[0].size() == self.total_nodes

class Problem8(Solution):
    def parse_input(self, input_data):
        output = []
        for line in input_data:
            coords = list(map(int, line.split(",")))
            output.append(Node(coords[0], coords[1], coords[2]))
        return output
    
    def part1(self, input_data):
        network = JunctionNetwork(input_data)
        # for key in network.available_connections:
        #     print(f"{key}: {network.available_connections[key]}")
        if len(input_data) >= 1000:
            network.connect_closest_nodes(1000)
        else:
            conns = network.connect_closest_nodes(10)
            # for conn in conns:
            #     print(conn)
            
            
        biggest_circuits = network.get_largest_circuits(3)
        # print(biggest_circuits)
        return math.prod([circuit.size() for circuit in biggest_circuits])
    
    def part2(self, input_data):
        network = JunctionNetwork(input_data)
        last_connection = None
        while not network.validate_complete_network():
            last_connection = network.connect_closest_nodes()
            # print(last_connection)
        return last_connection[0][0].get_x_pos() * last_connection[0][1].get_x_pos()
        
    
Problem8(suppress_actual=False).solve()