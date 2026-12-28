# Lab 01 Exercise 4: Dynamic Parking Rate
def get_hourly_rate(vehicle_type, hour):
    if vehicle_type == "Electric":
        price = 2.00
    elif vehicle_type == "Hybrid":
        if hour > 18.00:
            price = 2.00
        else:
            price = 5.00
    else:
        price = 5.00

    return price
print(get_hourly_rate("Hybrid", 23))  # Expected output: 2.00
print(get_hourly_rate("Hybrid", 13))  # Expected output: 5.00
print(get_hourly_rate("Sedan", 2))  # Expected output: 5.00