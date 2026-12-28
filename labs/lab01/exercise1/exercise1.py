# Lab 01 Exercise 1: Road Trip Budgeter

def is_budget_sufficient(one_way_km, budget):
    round_trip_fuel_cost = one_way_km * 0.4
    return budget >= round_trip_fuel_cost
