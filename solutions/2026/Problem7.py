import re
from collections import deque

from pip._internal import locations

from common.common import Solution


class Problem7(Solution):
    def parse_input(self, input_data):
        locations = {
            'exact': {},
            'offset': {},
            'between': {},
            'total': None
        }
        exact_patten = r"(\w+) is at (\d+),(\d+)"
        offset_pattern = r"(\w+) is ([+\-]\d+),([+\-]\d+) from (\w+)"
        between_pattern = r"(\w+) is between (\w+) and (\w+)"
        
        total = 0
        for line in input_data:
            total += 1
            exact_match = re.match(exact_patten, line)
            offset_match = re.match(offset_pattern, line)
            between_match = re.match(between_pattern, line)
            if exact_match:
                locations['exact'][exact_match.group(1)] = (int(exact_match.group(2)), int(exact_match.group(3)))
            elif offset_match:
                row = offset_match.group(2).replace('+','')
                col = offset_match.group(3).replace('+','')
                locations['offset'][offset_match.group(1)] = (int(row), int(col), offset_match.group(4))
            elif between_match:
                locations['between'][between_match.group(1)] = (between_match.group(2), between_match.group(3))
        
        reverse_offsets = {}
        for offset_id in locations['offset']:
            offset = locations['offset'][offset_id]
            reference = offset[2]
            self.log(f"Checking if {reference} can be solved normally. Exact: {reference in locations['exact']}, offset: {reference in locations['offset']}, Between: {reference in locations['between']}")
            if reference not in locations['exact'] and reference not in locations['offset'] and reference not in locations['between']:
                total += 1
                self.log(f"Generating reverse offset for {reference}")
                reverse_offsets[reference] = (offset[0]*-1, offset[1]*-1, offset_id) 
        self.log(f"Reverse offsets: {reverse_offsets}")
        if self.debug:
            input("Press enter to continue...")
        # locations['offset'] |= reverse_offsets
        for reverse_offset_id in reverse_offsets:
            original_offset = reverse_offsets[reverse_offset_id][2]
            locations['offset'][reverse_offset_id] = reverse_offsets[reverse_offset_id]
            del locations['offset'][original_offset]
        if self.debug:
            print(f"X data: {locations['offset'].get('X', False)}")
            input("press enter to continue...")
        locations['total'] = total
        return locations

    def solve_for(self, data, location_id):
        if location_id in data['exact']:
            return data['exact'][location_id]
        elif location_id in data['offset']:
            offset = data['offset'][location_id]
            reference_location = self.solve_for(data, offset[2])
            return (reference_location[0]+offset[0], reference_location[1]+offset[1])
        elif location_id in data['between']:
            between = data['between'][location_id]
            ref_a_location = self.solve_for(data, between[0])
            ref_b_location = self.solve_for(data, between[1])
            return (int((ref_a_location[0]+ref_b_location[0])/2), int((ref_a_location[1]+ref_b_location[1])/2))
    
    def solve_for_iterate(self, data, location_id):
        stack = [location_id]
        while len(stack) > 0:
            print(f"Stack size: {len(stack)}")
            self.log(f"Stack has {len(stack)} locations")
            location = stack.pop()
            self.log(f"Solving for location {location}")
            if location in stack:
                print(f"Cycle on location {location}, stack: {stack}")
                raise
            if location in data['exact']:
                self.log(f"Location {location} is exact, nothing to do")
                pass
            elif location in data['offset']:
                stack.append(location)
                offset = data['offset'][location]
                self.log(f"Location {location} is offset {offset}, putting back on stack")
                if offset[2] in data['exact']:
                    self.log(f"Offset reference is exact, solving for location {location}")
                    reference_location = data['exact'][offset[2]]
                    data['exact'][location] = (reference_location[0]+offset[0], reference_location[1]+offset[1])
                else:
                    self.log(f"Reference location {offset[2]} is not exact, adding to stack")
                    stack.append(offset[2])
            elif location in data['between']:
                self.log(f"Location {location} is between, putting back on stack")
                stack.append(location)
                between = data['between'][location]
                ref_a = between[0]
                ref_b = between[1]
                self.log(f"Location {location} is between {ref_a} and {ref_b}, putting back on stack")
                if ref_a in data['exact'] and ref_b in data['exact']:
                    self.log(f"Both reference locations are exact, solving for location {location}")
                    ref_a_location = data['exact'][ref_a]
                    ref_b_location = data['exact'][ref_b]
                    data['exact'][location] = (int((ref_a_location[0]+ref_b_location[0])/2), int((ref_a_location[1]+ref_b_location[1])/2))
                if ref_a not in data['exact']:
                    self.log(f"Reference location {ref_a} is not exact, adding to stack")
                    stack.append(ref_a)
                if ref_b not in data['exact']:
                    self.log(f"Reference location {ref_b} is not exact, adding to stack")
                    stack.append(ref_b)
            else:
                print(f"Can't find location {location} in the data, Stack: {stack}, Data: {data}")
                between_key = None
                between_mapping = None
                for key, mapping in data['between'].items():
                    if location in mapping:
                        between_key = key
                        between_mapping = mapping
                        self.log(f"Found reverse between mapping {key}: {mapping}")
                        self.log(f"{data['exact'][between_key]}")
                        self.log(f"{data['exact'][between_mapping[0]]}")
                        break
                raise
        return data['exact'][location_id]
    
    def part1(self, input_data):
        return self.solve_for(input_data, "SHOVEL")
    
    def part2(self, input_data):
        if input_data['total'] < 10:
            input_data['exact']['X'] = (0,0)
        return self.solve_for_iterate(input_data, "X")

Problem7(debug=True).solve()