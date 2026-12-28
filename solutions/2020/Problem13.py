from common.common import Solution

class BusSchedule:
    start_time = None
    ids = None

    def __init__(self, start):
        self.start_time = start
        self.ids = []

    def next_arrivals(self):
        arrivals = {}
        for bus_id in self.ids:
            arrivals[bus_id] = bus_id * (int(self.start_time / bus_id) + 1)
        return arrivals

class Problem13(Solution):
    def parse_input(self, input_data):
        bus = BusSchedule(int(input_data[0]))
        for item in input_data[1].split(","):
            if item != "x":
                bus.ids.append(int(item))
        return bus

    def part1(self, input_data):
        arrivals = input_data.next_arrivals()
        next_arrival = list(arrivals.items())[0]
        for arrival in list(arrivals.items()):
            if arrival[1] < next_arrival[1]:
                next_arrival = arrival
        return next_arrival[0] * (next_arrival[1] - input_data.start_time)

Problem13().solve()