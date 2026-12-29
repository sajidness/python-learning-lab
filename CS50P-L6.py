
#list
names = []
for _ in range(3):
    name = input("What's your name? ")
    names.append(name)
    #names.append(input("What's your name? "))  # i just can use these 1 line insteed of using 2 line and its pretty readbale
# i can print the names list...but lemme sort this list

for name in sorted(names):
    print(f"hello, {name}")




#File i/o

#writing

name = input("Enter your name? ")
#This code will overwirte
file = open("names.txt", "w")  #if names.txt does not exist with open file it will create one file
file.write(name)
file.close()


name = input("Enter your name? ")

file = open("names.txt","a")
file.write(f"{name}\n")  # i need to use (\n) otherwise the name will come one after one like(sajidsadmansanysovahush)
file.close()   #he i need to use close to close this file
  

name = input("Whats the name? ")

with open("names.txt", "a") as file:
    file.write(f"{name}\n")        #now no need to use close function bcz with open i need to use indentation..if i done writing on this i will switch to write code with no space that means this code is fininsed n it will automatically close


#assume im done writing now im gonna read

with open("names.txt", "r") as file:   #if im gonna read a existing file no need to use("r") bcz by default its in read mode 
    lines = file.readlines()

for line in lines:
    print("hello", line, end="")  #here i will see gaps between the lines looks ugly
                          # bcz in the text file i used new line symbol and print function always adds a new line..so i used (end="")
    print(f"hello, {line.rstrip()}")  # i can use rstrip() rather than end=""



# another way to read 
with open("names.txt") as file:
    for line in file:
        print("hello", line.rstrip())
# but its not sorted so now i wanna sort this.but in this code i cant sort bcz here i read one line then print it then read another line and print it...by this i cant sort these
#so i need to come with another way

names = []  #lets make a empty list

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())  #names.append(f"{line.rstrip()}")
# now i've read all the lines and store them in a list called names[]
# im done with the file now i have all the names in list

for name in sorted(names):  # by using sorted function i've sorted the names
    print("hello, "+ name)

#now we can do this more simply without bothering names list and second loop


with open("names.txt") as file:
    #for line in sorted(file,reverse=True): here i sorted from z to a
    for line in sorted(file):  #here i sorted the file
        print(f"hello, {line.rstrip()}")


# work with csv file


with open("stu.csv") as file:
    for line in file:
        row = line.strip().split(",")
        print(f"{row[0]} is in {row[1]}")

with open("stu.csv") as file:
    for line in file:
        name, house = line.strip().split(",") # in my stu.csv file i have 2 value in one row..its a python system that i can store them in two variables 
                                              # like  left one goes to name and the right one goes to house
        print(f"{name} is in {house}")       # now its more readable than previous one

#now lets sort this 

students =[]

with open ("stu.csv") as file:
    for line in file:
        name , house = line.strip().split(",")
        students.append(f"{name} is in {house}")

for student in sorted(students):
    print(student)


students =[]

with open ("stu.csv") as file:
    for line in file:
        name , house = line.strip().split(",")
        # student = {}  # creating a empty dict
        # student["name"] = name
        # student["house"] = house # insted of write these 3 lines i can write one line (student = {"name": name, "house": house})
        student = {"name": name, "house": house} # it directly creates a non empty dict witch contains name key and house key
        students.append(student)



for student in students:  # now i cant sort it here like [sorted(students)] bcz students are not names or sentences like before..its a dict now
    print(f"{student['name']} lives in {student['house']}")  # so here we are gonna tell out sort function to sort as a key 


students = []  # an empty list

with open("stu.csv") as file:
    for line in file:
        name, house = line.strip().split(",")
        student = { "name": name, "house": house} # making a dict and store the value
        students.append(student)  # append the dict in to the list

def get_name(student):  # student is a dict 
    return student["name"] # it will return name from that dict

def get_house(student):
    return student["house"]



for student in sorted(students, key=get_name,reverse= True):  # using key to how to sort this dict here i could sort by house as well
    print(f"{student['name']} lives in {student['house']}. ")


for student in sorted(students, key=get_house):     # here i sorted with house name
    print(f"{student['name']} lives in {student['house']}. ")


# using lambda
# lambda used when im dont need the name of a function to use later..its kinda anonymous function
# i can use multiple peramertres like lambda student, x, y: student[name],student[house]
students = []  # an empty list

with open("stu.csv") as file:
    for line in file:
        name, house = line.strip().split(",")
        student = { "name": name, "house": house} # making a dict and store the value
        students.append(student)  # append the dict in to the list



# insted of using function here bcz im gonna call this function leter it justs used in here
# i can call lamda function here(key=lambda student:student["name"]) this is equivalent to get_name funtion 
for student in sorted(students, key=lambda student: student["name"]): 
    print(f"{student['name']} lives in {student['house']}. ")


for student in sorted(students, key=lambda student: student["house"]):    
    print(f"{student['name']} lives in {student['house']}. ")



import csv

students = []  

with open("sts.csv") as file:  # in sts,csv file i used header name and home
    reader = csv.DictReader(file)   # i read this by dict it will retunr a dict

    for row in reader:
        students.append({"name": row["name"], "home": row["home"]})
# with this code if i swap the name and home header the value will be swaped

for student in sorted(students, key=lambda student: student["name"]): 
    print(f"{student['name']} is from {student['home']}. ")


import csv

students = []  

with open("sts.csv") as file:  # in sts,csv file i used header name and home
    reader = csv.DictReader(file)   # i read this by dict it will retunr a dict # DictReader is very powerfull

    for row in reader:
        students.append({"name": row["name"], "home": row["home"], "house": row["house"]})
# with this code if i swap the name and home header the value will be swaped

for student in sorted(students, key=lambda student: student["name"]): 
    print(f"{student['name']} is from {student['home']} lives at house no:{student['house']}. ")


# append something with writer function
import csv

name = input("what's your name? ")
home = input("Where's your home? ")

with open("sts.csv", "a", newline= "") as file:
    writer = csv.writer(file)
    writer.writerow([name, home])

# DictWriter
import csv

name = input("what's your name? ")
home = input("Where's your home? ")

with open("sts.csv", "a", newline= "") as file:
    writer = csv.DictWriter(file, fieldnames=["name","home"])  # used fieldnames so that dict can recognize the header name and home in the csv csv file
    writer.writerow({"name": name, "home": home})
    writer.writerow({"home": home, "name": name})  # bcz i used fieldnames....it doesnt matter in my csv file it will store the value as header



import sys

from PIL import Image

images = []

for arg in sys.argv[1:]:
    image = Image.open(arg)
    images.append(image)

images[0].save(
    "costumes.gif", save_all=True, append_images=[images[1]], duration= 200, loop =5
)