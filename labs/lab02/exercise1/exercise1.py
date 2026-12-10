# Lab 02 Exercise 1: Mall Parking

import math

#code for Exercise 1: Mall Parking
def plate_name():
    return input("Enter plate number:")

def time_to_minutes(entry_hour,entry_minutes,exit_hour,exit_minute):
    entry_in_minutes = entry_hour * 60 + entry_minutes
    exit_in_minutes = exit_hour * 60 + exit_minute 
    minutes_parked = exit_in_minutes - entry_in_minutes
    return minutes_parked

def calculate_parking_fee(minutes_parked):
    if minutes_parked <= 15:
        fee = 0
    else:
        extra_hours = math.ceil((minutes_parked - 60) / 60)
        fee = 3 + extra_hours * 2
        if fee > 20:
            fee = 20
    return fee

plate = plate_name()
minutes_parked = time_to_minutes()
fee = calculate_parking_fee()
print(f"{plate}: {minutes_parked} min, RM{fee:.2f}")
