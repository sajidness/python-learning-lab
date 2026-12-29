# while loop
 
i = 0
while i  <= 2:
    print(f"{i}. meow")
    i += 1 

#for loop

for i in [1 ,2, 3]:
    print("meow")


for i in range(4):
    print("meow")


print("meow\n" * 3, end ="")


while True:
    n = int(input("What's n? "))
    if n < 0:
        continue
    else:
        break

while True:
    n = int(input("What's n? "))
    if n > 0:
        break

for _ in range(n):
    print("meow")



def main():
    number = get_number()
    meow(number)


def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            break
    return n


def meow(n):
    for _ in range(n):
        print("meow")



main()



students = ["sajid", "sadman", "Sany"]

for student in students:
    print(student)

for i in range(len(students)):
    print(i + 1  , students[i])




students = {"Sajid": "Sany",
            "Sadman":"Sany",
            "Tasneem":"Rahman",
            "Tauhid":"Rahman"
}

print(students["Sajid"])
print(students["Sadman"])
print(students["Tasneem"])
print(students["Tauhid"])


for student in students:
    print(student)       # We will get the keys only

for student in students:
    print(student,students[student], sep = ", ")  #we will get the key and value..i used sep to separate them
                            


students = [
    {"name":"Sajid","house":"Talukdar","hobby":"gaming"},
    {"name":"Tasneem","house":"Rahman","hobby":"read"},
    {"name":"Sadman","house":"Talukdar","hobby":"cricket"},
    {"name":"Tauhid","house":"Rahman","hobby":None}
]

for student in students:
    print(student["name"],student["house"],student["hobby"],sep = ", ")


#project

def main():
    print_column(3)

def print_column(height):
    for _ in range(height):
        print("#" * height, end ="")

main()


def main():
    print_row(4)

def print_row(width):
    print("?" * width)

main()


def main():
    print_square(3)

def print_square(size):
    # for each row in square
    for i in range(size):
        #f for each brick in row
        for j in range(size):
            # print brick
            print("#", end = "")

        print()

main()

def main():
    print_square(3)

def print_square(n):
    for i in range(n):
        print("#" * n)

main()


      















