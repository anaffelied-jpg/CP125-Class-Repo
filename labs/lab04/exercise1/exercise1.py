# Lab 04 Exercise 1: Above the Class Average
def count_above_average(marks):
    ave = sum(marks) / len(marks)
    count = 0
    for item in marks:
        if item > ave:
            count += 1
    return count