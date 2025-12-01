print("=== CASTING DATA TYPES ===")
# cast from str to int
str_numbers = "456"
str_numbers_to_int = int(str_numbers)
print("Before casting :", str_numbers, ", the data type is", type(str_numbers))
print("After casting  :", str_numbers_to_int, ", the data type is", type(str_numbers_to_int))

print("\n=== CASTING int to str ===")
integer = 12345
integer_to_str = str(integer)
print("Before casting :", integer, ", the data type is", type(integer))
print("After casting  :", integer_to_str, ", the data type is", type(integer_to_str))

print("\n=== CASTING int to bool ===")
num_int = 1
num_bool = bool(num_int)
print(num_bool, type(num_bool))
num_int = 0
num_bool = bool(num_int)
print(num_bool, type(num_bool))


print("\n=== COMPARISON OPERATORS ===")
print(8 == 8)
print(8 != 9)
print(8 > 9)
print(8 < 9)
print(8 <= 9)
print(9 >= 9)


print("\n=== LOGICAL OPERATORS ===")
a = True
b = True
print(a and b)
print(a or b)
print(not b)
print(5 > 6 and 6 < 7)


print("\n=== ARITHMETIC OPERATORS ===")
e = 8
f = 2
print("Sum:", e + f)
print("Reduction:", e - f)
print("Multiplication:", e * f)
print("Division:", e / f)
print("Modulo:", e % f)
print("Power:", e ** f)


print("\n=== INPUT OUTPUT (Tanpa Input) ===")
name = "Parman"
age = 24
print("Name:", name)
print("Age:", age)
print('Hi all! I am', name, 'age', age, 'years old')
print(f'Hi all! I am {name} age {age} years old')
print('Hi all! I am %s age %d years old' % (name, age))
print("=" * 30)
print("Temperature Calculator Program")
print("=" * 30)


print("\n=== CONDITIONALES & EXCEPTION HANDLING ===")
your_GPA = 3.85  # contoh biar bisa running otomatis

try:
    if 4.0 >= your_GPA >= 0.0:
        if 4.0 >= your_GPA >= 3.80:
            print(f"Damn you've got a magna cumlaude with your {your_GPA} GPA")
        elif 3.50 <= your_GPA < 3.80:
            print(f"Cool!! You've got a cumlaude with your {your_GPA} GPA")
        elif 3.00 <= your_GPA < 3.50:
            print("You've got a stable GPA tho")
        elif your_GPA < 3.0:
            print("You need a stable GPA")
    else:
        print(f"Sorry, your GPA {your_GPA} is invalid")
except:
    print("Please enter a valid GPA")


print("\n=== MATCH CASE ===")
status_code = 200  # contoh
try:
    print("Your code means:")
    match status_code:
        case 200:
            print("Success!")
        case 400:
            print("Bad Request")
        case 401:
            print("Unauthorized")
        case 402:
            print("Payment Required")
        case 403:
            print("Forbidden")
        case 404:
            print("Not Found")
        case 500:
            print("Internal Server Error")
except:
    print("Please enter a valid status code")


print("\n=== TERNARY ===")
a = 3
b = "Even Numbers" if a % 2 == 0 else "Odd Numbers"
print(b)


print("\n=== FOR LOOPS ===")
for i in range(5):
    print(i)

print("=" * 50)
for i in range(5):
    print("Data science is easy!")

print("=" * 50)
for i in range(1, 5, 2):
    print("Data science is easy!")

word = "I want to master data science"
print("\nLetters:")
for letter in word:
    print(letter)

print("\nEnumerate:")
for m, n in enumerate(word):
    print(f"Index {m}. {n}")

print("\nBackwards Loop:")
for i in range(5, 1, -1):
    print("I want big data's")

print("\nKeyword control:")
for i in range(5):
    if i == 2:
        continue
    if i == 4:
        break
    print(i)


print("\n=== WHILE LOOP ===")
count = 0
while count < 4:
    print("Keep the spirits up interns!")
    count += 1

print("\n=== END OF PROGRAM ===")
