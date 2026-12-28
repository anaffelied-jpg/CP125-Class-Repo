# Lab 01 Exercise 5: Triangle Checker
def  is_valid_triangle(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return False
    elif a + b > c and a + c > b and b + c > a:
        return True
    else:
        return False
print(is_valid_triangle(3, 4, 5))  # Expected output: True
print(is_valid_triangle(1, 2, 3))  # Expected output: False