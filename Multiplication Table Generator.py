print("===== Multiplication Table Generator =====")

# Input number
num = int(input("Enter a number to generate its multiplication table: "))

# Input limit (how many multiples)
limit = int(input("Enter the limit (how many multiples): "))

print(f"\nMultiplication Table of {num} up to {limit}:\n")

for i in range(1, limit + 1):
    print(f"{num} x {i} = {num * i}")
