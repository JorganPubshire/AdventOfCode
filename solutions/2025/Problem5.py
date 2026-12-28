import sys

from common.common import Solution

class Range():
    range_start = None
    range_end = None

    def __init__(self, range_start, range_end):
        self.range_start = range_start
        self.range_end = range_end

    def merge(self, next_range):
        if next_range.range_start <= self.range_end:
            self.range_end = max(self.range_end, next_range.range_end)
            return True
        return False

    def contains(self, value):
        return self.range_start <= value <= self.range_end

    def size(self):
        return self.range_end - self.range_start + 1

    def __lt__(self, other):
        return self.range_start < other.range_start or (self.range_start == other.range_start and self.range_end < other.range_end)

    def __str__(self):
        return f"Range({self.range_start}, {self.range_end})"

    def __repr__(self):
        return str(self)

class FreshnessDatabase:
    fresh_ranges = None

    def __init__(self, ranges=None):
        self.fresh_ranges = []
        if ranges:
            for cur_range in ranges:
                self.add_range(cur_range)

    def add_range(self, range_val):
        self.fresh_ranges.append(Range(range_val[0], range_val[1]))

    def check_freshness(self, ingredient):
        for check_range in self.fresh_ranges:
            if check_range.contains(ingredient):
                return True
        return False

    def consolidate_ranges(self):
        print(f"Consolidating ranges: {self.fresh_ranges}")
        self.fresh_ranges.sort()
        consolidated = []
        last_range = self.fresh_ranges[0]
        for i in range(1, len(self.fresh_ranges)):
            current_range = self.fresh_ranges[i]
            if not last_range.merge(current_range):
                consolidated.append(last_range)
                last_range = current_range
        consolidated.append(last_range)
        self.fresh_ranges = consolidated
        print(f"Consolidated ranges: {self.fresh_ranges}")

    def count_fresh_ingredients(self):
        self.consolidate_ranges()
        count = 0
        for cur_range in self.fresh_ranges:
            count += cur_range.size()
        return count

    def __str__(self):
        return str(self.fresh_ranges)

    def __repr__(self):
        return str(self)

class Problem5(Solution):
    def parse_input(self, input_data):
        read_ranges = True
        freshness = []
        check_ingredients = []
        for line in input_data:
            if line == "":
                read_ranges = False
                continue
            if read_ranges:
                freshness.append(list(map(int, line.split("-"))))
            else:
                check_ingredients.append(int(line))
        print(freshness)
        return freshness, check_ingredients

    def part1(self, input_data):
        freshness, check_ingredients = FreshnessDatabase(input_data[0]), input_data[1]
        fresh_count = 0
        for ingredient in check_ingredients:
            if freshness.check_freshness(ingredient):
                fresh_count += 1
        return fresh_count

    #Counting takes a long time, consider calculating size of ranges and excluding overlaps
    def part2(self, input_data):
        freshness = FreshnessDatabase(input_data[0])
        print(freshness)
        return freshness.count_fresh_ingredients()




Problem5().solve()