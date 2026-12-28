from common.common import Solution
import string

class Problem6(Solution):
    def part1(self, input_data):
        acc = 0
        votes = set()
        for data in input_data:
            if data == "":
                acc += len(votes)
                votes = set()
            else:
                votes = votes.union(set(list(data)))
        acc += len(votes)
        return acc

    def part2(self, input_data):
        acc = 0
        votes = set(list(string.ascii_lowercase))
        for data in input_data:
            if data == "":
                acc += len(votes)
                votes = set(list(string.ascii_lowercase))
            else:
                votes = votes.intersection(set(list(data)))
        acc += len(votes)
        return acc


Problem6().solve()