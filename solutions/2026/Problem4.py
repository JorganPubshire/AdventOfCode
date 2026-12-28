import time

from common.common import Solution

class Problem4(Solution):
    def test_pattern(self, pattern, barcode):
        for i, value in enumerate(barcode):
            pattern_idx = i % len(pattern)
            if barcode[i] != pattern[pattern_idx] and barcode[i] != '?':
                return False
        return True
    
    def generate_patterns(self, barcode, length):
        patterns = ['']
        for i in range(length):
            if barcode[i] != '?':
                for j, pattern in enumerate(patterns):
                    patterns[j] += barcode[i]
            else:
                new_patterns = []
                for pattern in patterns:
                    for c in 'roygbv':
                        new_patterns.append(pattern + c)
                patterns = new_patterns
        return patterns
    
    def min_pattern(self, barcode):
        for i in range(1, len(barcode)):
            patterns = self.generate_patterns(barcode, i)
            for pattern in patterns:
                if self.test_pattern(pattern, barcode):
                    self.log(F"Pattern {pattern} of length {len(pattern)} matches barcode {barcode}")
                    return i
        return len(barcode)
    
    def test_pattern2(self, pattern, barcode):
        pattern = list(pattern)
        for i, value in enumerate(barcode):
            pattern_idx = i % len(pattern)
            pattern_value = pattern[pattern_idx]
            if value == pattern_value == '?':
                pass
            elif value == pattern_value != '?':
                pass
            elif value != pattern_value and value == '?':
                pass
            elif value != pattern_value and pattern_value == '?':
                pattern[pattern_idx] = value
            else:
                return False
        return True
    
    def min_pattern2(self, barcode):
        for i in range(1, len(barcode)):
            pattern = barcode[:i]
            if self.test_pattern2(pattern, barcode):
                return i
        return len(barcode)
    
    def part1(self, input_data):
        count = 0
        for barcode in input_data:
            count += self.min_pattern(barcode)
        return count
    
    def part2(self, input_data):
        start_time = time.perf_counter()
        barcode = ''.join(input_data)
        print(barcode)
        pattern_length = self.min_pattern2(barcode)
        end_time = time.perf_counter()
        self.log(f"Took {end_time - start_time:.6f} seconds")
        return pattern_length
    
Problem4(suppress_actual=False, debug=True).solve()