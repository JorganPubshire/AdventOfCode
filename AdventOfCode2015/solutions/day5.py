from common.common import *
import re

restricted = ['ab', 'cd', 'pq', 'xy']
# vowels = "a|e|i|o|u"

def vowel_check(string):
    return len(re.findall(r'[aeiou]', string)) >= 3

def double_letter_check(string):
    for i in range(len(string)-1):
        if string[i] == string[i+1]:
            return True
    return False

def restricted_word_check(string):
    for word in restricted:
        if word in string:
            return False
    return True

def repeated_pair_check(string):
    for i in range(len(string)-1):
        pair = string[i:i+2]
        if pair in string[i+2:]:
            return True
    return False

def repeat_with_separation_check(string):
    for i in range(len(string) - 2):
        if string[i] == string[i + 2]:
            return True
    return False

def day1(strings):
    total = 0
    for string in strings:
        if vowel_check(string) and double_letter_check(string) and restricted_word_check(string):
            total += 1
    return total

def day2(strings):
    total = 0
    for string in strings:
        if repeated_pair_check(string) and repeat_with_separation_check(string):
            total += 1
    return total

data = read_input(5)
print(f'Part 1: {day1(data)}')
print(f'Part 2: {day2(data)}')