#Functions & variables

print("Hello, world")


# taking input from a user
name = input("What's your name? ")

"""   name = name.strip() # Remove whitespace(space before string) from str...means if the user hit some space while input his name it will remove the spaces
name= name.capitalize() #Capitalize the first letter
name = name.title()   #This will capitalize the 1st letter of every word and make the other letter info smallercase     """

# Remove whitespace & capitalize user's name
name = name.strip().title()  # we can use 2 or more functions like this

""" The most easy way to do this is:
name = input("What's your name? ").strip().title()"""



#Say hello to user
#Three different ways to use the variable(for here it's "name") into print function

print("Hello,", name) #we used one argument here  #it automatically inserts a space
print("Hello, " + name) # we used two arguments here # we have to make a space manually inside the (" ")
print(f"Hello, {name}") #its called (format or f) srting # we have to make a space manually before ({}) this.

print("Hello, ", end="???")  # changed the end papameter
print(name)

print("Hello,", name, sep= "???") # i changed the space parameter


# Split user's name into first, second  & last name

first, second, last = name.split("$")

print(f"Hello, {first}")
print(f"Hello, {last}")
print(f"Hello, {second}")


# making a calculator

x = float(input("What's x? "))
y = float(input("What's y? "))

sum = x / y   #(x+y / X-y / x*y)

print(f"{sum:.2f}")   #we will get 2 digit after floating point by using this(:.2f or :.3f)
                      # we can use (sum = round(x / y, 2))  it will also provide 2 digit after floating point
                      #print(f"{sum:,}")   #  by using this (:,) a separator(,) will appear after every 3 digit like american style

#create my own function



def hello(to="world"):
    print("hello,", to)

hello()
name = input("What's your name? ")

hello(name)



def main():
    x = int(input("what's x? "))
    print(f"x squared is {square(x)}")
   

def square(n):
    return pow(n, 2)

main()










