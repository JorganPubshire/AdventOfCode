from common.common import Solution

class Robot:
    waypoints = list("roygbv")
    idx = None
    program = None
    logger = None
    
    def __init__(self, program):
        self.idx = 0
        self.program = program
        
    def execute(self):
        distance_travelled = 0
        for step in self.program:
            waypoint_idx = self.waypoints.index(step)
            if waypoint_idx == self.idx:
                distance_travelled += len(self.waypoints)
            elif waypoint_idx < self.idx:
                distance_travelled += len(self.waypoints) - self.idx + waypoint_idx
            else:
                distance_travelled += waypoint_idx - self.idx
            self.idx = waypoint_idx
        return distance_travelled
    
    def maximize(self):
        symbol_count = {}
        for waypoint in self.waypoints:
            symbol_count[waypoint] = self.program.count(waypoint)
        new_order = list("rvbgyo")
        new_program = []
        for symbol in new_order:
            for i in range(symbol_count[symbol]):
                new_program.append(symbol)
        print(f"Recalculated program {''.join(self.program)} -> {''.join(new_program)}")
        self.program = new_program

class Problem2(Solution):
    def parse_input(self, input_data):
        return list(input_data[0])
    
    def part1(self, input_data):
        robot = Robot(input_data)
        return robot.execute()
    
    def part2(self, input_data):
        robot = Robot(input_data)
        robot.maximize()
        return robot.execute()

Problem2(suppress_actual=False, debug=True, examples=8).solve()