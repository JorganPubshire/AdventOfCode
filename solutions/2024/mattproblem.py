file = open("../input/mattproblem.in", "r")

durations = list(map(int,file.readline().strip().split(",")))
start_times = list(map(int,file.readline().strip().split(",")))

max_gap = 15
min_streak_len = 3
longest_streak = 0

cur_streak = []
for i in range(1,len(start_times)):
    prev_start = start_times[i-1]
    cur_start = start_times[i]
    duration = durations[i-1]
    gap = cur_start - (prev_start + duration)
    if gap <= max_gap:
        cur_streak.append(duration)
    else:
        if len(cur_streak) >= min_streak_len:
            if len(cur_streak) > longest_streak:
                longest_streak = len(cur_streak)
        cur_streak = []
if len(cur_streak) >= min_streak_len:
    if len(cur_streak) > longest_streak:
        longest_streak = len(cur_streak)

print(longest_streak)
