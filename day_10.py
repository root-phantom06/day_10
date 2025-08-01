from data.countries import countries

# Number 1
print("===Iteration 0 to 10===")
print("With For loop")
for Number in range(11):
    print(Number)

print("With while loop")
number = 0
while number <= 10:
    print(number)
    number += 1

# Number 2
print("===Iteration 10 to 0===")
print("With for loop")
for number in range(10, -1, -1):
    print(number)

print("with while loop")
number = 10
while number >= 0:
    print(number)
    number -= 1

# Number 3

print("Triangle with #")
for n in range(8):
    print("#" * n)

# Number 4
print("Square with #")
for n in range(8):
    for m in range(8):
        print("#", end=" ")
    print()


# Number 5
print("Multiplication table by 10")
for n in range(11):
    print(f"{n} x {n} = {n * n}")

# Number 6
lst = ["Python", "Numpy", "Pandas", "Django", "Flask"]

for item in lst:
    if item == "Python":
        print(f"This is {item}, the principal langage")
    elif item == "Numpy" or item == "Pandas":
        print(f"{item} is a Python library")
    else:
        print(f"{item} is a Python framework for web")


# Number 7
print("====Display of even numbers====")
for number in range(0, 100, 2):
    print(number, end=" ")
    if number % 10 == 0 and number != 0:
        print()


# Number 8
print("\n====Display of odd numbers====")
for number in range(100, -1, -3):
    print(number, end=" ")
    if number % 10 == 0 and number != 100:
        print()
print()


# Level 2
# Number 1
number = 0
sum = 0
while number <= 100:
    sum += number
    number += 1
print(f"The sum of all numbers is {sum}")

# Number 2
number = 0
even_numbers_sum = 0
odd_numbers_sum = 0

while number <= 100:
    if number % 2 == 0:
        even_numbers_sum += number
    else:
        odd_numbers_sum += number
    number += 1
print(
    f"The sum of all evens is {even_numbers_sum}. And the sum of all odds is {odd_numbers_sum}."
)

# Level 3
# Number 1
print("===Extraction of countries that contain the word land===")
countries_extracted = []
for country in countries:
    if "land" in country:
        countries_extracted.append(country)
print(
    f"The countries that contains the word 'land' are : {' '.join(countries_extracted)}"
)
