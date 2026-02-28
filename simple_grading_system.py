print("SIMPLE GRADING SYSTEM")

try:
    mark = int(input("Enter your marks (0–100): "))
except ValueError:
    print("Invalid input. Please enter a number.")
    exit()

if mark < 0 or mark > 100:
    print("Marks must be between 0 and 100.")
elif mark > 90:
    print("A+")
elif mark > 85:
    print("A")
elif mark > 80:
    print("A-")
elif mark > 75:
    print("B+")
elif mark > 70:
    print("B")
elif mark > 65:
    print("B-")
elif mark > 60:
    print("C+")
elif mark > 50:
    print("C")
elif mark > 45:
    print("C-")
elif mark > 40:
    print("D")
else:
    print("Failed")