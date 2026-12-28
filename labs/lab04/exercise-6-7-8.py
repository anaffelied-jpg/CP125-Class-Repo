#"""Overdraft Days exercise 6"""

def find_overdraft_days(balance, money_out):
    day = []   
    for i in range(len(money_out)):
        balance = balance + money_out[i]
        if balance < 0:
            day.append(i)

    return day

# tests:
print(find_overdraft_days(100, [-50, -80, -10, 200, -300]))                 # [1, 2, 4]
print(find_overdraft_days(50, [20, -10] ))          # [ ]
print(find_overdraft_days(0, [-1, 1, -1]))    # [0, 2]

# excercise 7 LONGEST DRY SPELL
def get_dry_spells(rainfall):
    lengths = []
    streak = 0
    for i in range(len(rainfall)):
        if rainfall[i] == 0:
            streak = streak + 1
        else:
            if streak > 0:
                lengths.append(streak)
            streak = 0
    if streak > 0:
        lengths.append(streak)

    return lengths

def find_longest_dry_spell(rainfall):
    spells = get_dry_spells(rainfall)

    if len(spells) == 0:
        return 0

    longest = spells[0]
    for i in range(1, len(spells)):
        if spells[i] > longest:
            longest = spells[i]

    return longest  


# test 1:
print(get_dry_spells([0, 0, 5, 0, 0, 0, 2, 0])) # [2, 3, 1]
print(find_longest_dry_spell([0, 0, 5, 0, 0, 0, 2, 0])) # 3

# test 2:
print(get_dry_spells([0, 4, 0, 0])) # [1, 2]
print(find_longest_dry_spell([0, 4, 0, 0])) # 2

# Exercise 8 : Personal Bests
def find_personal_bests(race_times):
    personal_best = []
    best_time = race_times[0]
    for i in range (len(race_times)):
        if race_times[i] < best_time:
            personal_best.append(i)
            best_time = race_times[i]
    return personal_best

# tests 1:
print(find_personal_bests([60, 50, 55, 52]))  # [0,1]

# test 2:
print(find_personal_bests([60, 58, 59, 55, 55, 57]))  # [0,1,3]

# test 3:
print(find_personal_bests([50, 52, 54]))  # [0]
