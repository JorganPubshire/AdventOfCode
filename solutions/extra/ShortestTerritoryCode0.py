from collections import deque
from common.common import Solution

class TerritoryTree:
    root = None
    nodes = None
    
    def __init__(self):
        self.root = TerritoryNode()
    
    def add_territory(self, name, territory_code):
        cur_node = self.root
        territories = deque(territory_code)
        while territories:
            cur_territory = territories.popleft()
            next_node = cur_node.get_or_create(cur_territory)
            next_node.parent = cur_node
            cur_node.names.add(name)
            next_node.names.add(name)
            cur_node = next_node
    
    def minimize_territories(self):
        minimal_territories = {}
        queue = deque(list(self.root.children.values()))
        while queue:
            cur_node = queue.popleft()
            name = list(cur_node.names)[0]
            # print(cur_node)
            if len(cur_node.names) == 1 and len(cur_node.parent.names) > 1:
                if name not in minimal_territories:
                    minimal_territories[name] = set()
                minimal_territories[name].add(cur_node.to_code())
            else:
                for child in cur_node.children.values():
                    queue.append(child)
        return minimal_territories 

class TerritoryNode:
    value = None
    parent = None
    children = None
    names = None
    
    def __init__(self, value=None, parent=None):
        self.value = value
        self.parent = parent
        self.children = {}
        self.names = set()

    def get_or_create(self, node_id):
        if node_id not in self.children:
            self.children[node_id] = TerritoryNode(node_id)
        return self.children[node_id]
    
    def to_code(self):
        code = []
        cur_node = self
        while cur_node.value is not None:
            code.append(cur_node.value)
            cur_node = cur_node.parent
        return " - ".join(reversed(code))
    
    
    def __repr__(self):
        return self.value
    
    def __str__(self):
        return f"(id: {self.value}, names: {self.names}, children: {self.children.keys()})"
        

class ShortestTerritoryCode0(Solution):
    def parse_input(self, input_data):
        territory_codes = {}
        for line in input_data:
            parts = line.split('\t')
            territory_code = parts[1].split(" - ")
            if parts[0] not in territory_codes:
                territory_codes[parts[0]] = []
            territory_codes[parts[0]].append(territory_code)
        return territory_codes
    
    def part1(self, input_data):
        tree = TerritoryTree()
        for name in input_data:
            for territory_code in input_data[name]:
                tree.add_territory(name, territory_code)
        
        # stack = [tree.root]
        # while len(stack) > 0:
        #     cur_node = stack.pop()
        #     print(cur_node)
        #     for child in cur_node.children.values():
        #         stack.append(child)        
        return tree.minimize_territories()

ShortestTerritoryCode0(suppress_actual=True).solve()