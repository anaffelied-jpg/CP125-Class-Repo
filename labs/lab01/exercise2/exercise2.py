# Lab 01 Exercise 2: Camping Logistics
import math
def calculate_tent_cost(participants, tent_capacity, tent_price):
  
    # Calculate the number of tents needed
    num_tents = math.ceil(participants / tent_capacity)

    # Calculate the total cost
    total_cost = num_tents * tent_price
    return total_cost

print(calculate_tent_cost(12, 4, 100))  # 300(output)
print(calculate_tent_cost(13, 4, 100))  # 400(output)