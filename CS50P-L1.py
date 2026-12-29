#Conditional

# if/elif/else
x = int(input("What's x? "))
y = int(input("What's y? "))

if (x < y):      # in this line this part(x < y) is called boolean expression
    print("X is less than y")
elif (x > y):
    print("X is gretaer than y")
else:
    print("X is equal to y")

# or if one statement is true the output will be true
if (x > y or x < y):
    print("X is not equal to y")
else:
    print("X is  equal to y")

# != not equal
if (x != y):
    print("X is not equal to y")
else:
    print("X is  equal to y")



score = int(input("Score: "))

if (score >= 90 and score <= 100):
    print("Grade: A")
elif (score >= 80 and score < 90):
    print("Grade: B")
elif (score >= 70 and score < 80):
    print("Grade: C")
elif(score >= 60 and score < 70):
    print("Grade: D")
else:
    print("Grade: F")


def main():
    x = int(input("What's x? "))

    if is_even(x):
        print("Even")
    else:
        print("Odd")

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

main()


def main():
    x = int(input("What's x? "))

    if is_even(x):
        print("Even")
    else:
        print("Odd")

def is_even(n):
    return (n % 2 == 0)

main()



name = input("What's your name? ").capitalize()

match name:
    case "Sajid":
        print("Sany")
    case "Sadman":
        print("Sany")
    case "Ron":
        print("hasan")
    case "Draco":
        print("Nail")
    case _:
        print("Who?")


name = input("What's your name? ").capitalize()

match name:
    case "Sajid" | "Sadman" | "Tasneem" :
        print("Sany")
    case "Ron":
        print("hasan")
    case "Draco":
        print("Nail")
    case _:
        print("Who?")
