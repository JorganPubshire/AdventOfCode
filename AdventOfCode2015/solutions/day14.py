from common.common import read_input
import re

class Reindeer:
    def __init__(self, name, velocity, endurance, rest):
        self.name = name
        self.velocity = velocity
        self.endurance = endurance
        self.rest = rest
        self.distance = 0
        self.points = 0
        self.endurance_remaining = self.endurance
        self.rest_remaining = self.rest

    def tick(self):
        if self.endurance_remaining > 0:
            self.distance += self.velocity
            self.endurance_remaining -= 1
        elif self.rest_remaining > 0:
            self.rest_remaining -= 1
            if self.rest_remaining == 0:
                self.endurance_remaining = self.endurance
                self.rest_remaining = self.rest
        return self.distance

    def award(self, target):
        if self.distance >= target:
            self.points += 1
        return self.points

    def get_points(self):
        return self.points

    def fly(self, seconds):
        distance = 0
        while seconds > 0:
            if self.endurance <= seconds:
                distance += self.endurance * self.velocity
                seconds -= self.endurance + self.rest
            else:
                distance += seconds * self.velocity
                seconds = 0
        return distance

    def __repr__(self):
        return str(self)

    def __str__(self):
        return f"Name: {self.name}, Distance: {self.distance}, Points: {self.points}"

def part1(data, seconds):
    dists = []
    for line in data:
        match = re.fullmatch("(?P<name>.+) can fly (?P<velocity>\d+) km/s for (?P<endurance>\d+) seconds, but then must rest for (?P<rest>\d+) seconds.", line.strip())
        dists.append(Reindeer(match.group("name"), int(match.group("velocity")), int(match.group("endurance")), int(match.group("rest"))).fly(seconds))
    return max(dists)

def part2(data, seconds):
    dists = {}
    for line in data:
        match = re.fullmatch("(?P<name>.+) can fly (?P<velocity>\d+) km/s for (?P<endurance>\d+) seconds, but then must rest for (?P<rest>\d+) seconds.", line.strip())
        dists[Reindeer(match.group("name"), int(match.group("velocity")), int(match.group("endurance")), int(match.group("rest")))] = 0
    for _ in range(seconds):
        for reindeer in dists:
            dists[reindeer] = reindeer.tick()
        max_dist = max(dists.values())
        for reindeer in dists:
            reindeer.award(max_dist)
    max_points = 0
    for reindeer in dists:
        # print(reindeer)
        if reindeer.points > max_points:
            max_points = reindeer.points
    return max_points

data_in = read_input(14)
print(f"Part 1: {part1(data_in, 2503)}")
print(f"Part 2: {part2(data_in, 2503)}")