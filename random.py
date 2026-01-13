import random

# 3-digit code: each digit between 0 and 9
code_3_digit = [random.randint(0, 9) for _ in range(3)]

# 4-digit code: each digit between 1 and 6
code_4_digit = [random.randint(1, 6) for _ in range(4)]

print("3-digit combination (0–9):", code_3_digit)
print("4-digit combination (1–6):", code_4_digit)