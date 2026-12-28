import re
from common.common import Solution
from collections import deque

class Device:
    name = None
    ins = None
    outs = None

    def __init__(self, name):
        self.name = name
        self.ins = []
        self.outs = []
    
    def attach_to(self, target):
        self.outs.append(target)
        target.ins.append(self)

    def __str__(self):
        return f"{{Name: {self.name}, Inputs: {[in_dev.name for in_dev in self.ins]}, Outputs: {[out.name for out in self.outs]}}}"

    def __repr__(self):
        return self.__str__()
        
class Problem11(Solution):
    def parse_input(self, input_data):
        devices = {}
        line_pattern = r"([a-z]+): ([a-z\s]+)"
        for line in input_data:
            match = re.match(line_pattern, line)
            from_device_name = match.group(1)
            to_device_names =  match.group(2).split(" ")
            for device_name in [from_device_name] + to_device_names:
                self.log(f"Testing existence of {device_name}")
                if device_name not in devices:
                    devices[device_name] = Device(device_name)
                    self.log(f"Created new device {device_name}")
            from_device = devices[from_device_name]
            for to_device_name in to_device_names:
                to_device = devices[to_device_name]
                from_device.attach_to(to_device)
        return devices
    
    def part1(self, input_data):
        print(input_data)
        traverse = deque([(input_data['out'], [])])
        path_count = 0
        while len(traverse) > 0:
            print(len(traverse))
            device, path = traverse.popleft()
            in_devices = device.ins
            for in_device in in_devices:
                if in_device.name == 'you':
                    self.log(f"Found path {path}")
                    path_count += 1
                elif in_device.name in path:
                    self.log(f"Found a loop on {in_device.name}, {path}")
                else:
                    traverse.append((in_device, [in_device.name] + path))
        return path_count
            
Problem11(suppress_actual=False, debug=True).solve()