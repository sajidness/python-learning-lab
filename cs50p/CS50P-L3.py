# Exceptions
# It means problem in my code
# (try,except,else,pass statement)



def main():
    x = get_int()
    print(f"x is {x}")

def get_int():
    while True:
        try:
            x = int(input("what's x? "))
        except:
            print("x is not an integer")
        else:
            break  # here we can use return only...bcz return is very strong..it automatically break the loop and return my value
    return x        # so we can just write(else:
                    #                           return x) so i can minimize / shorter my code


main()

# shorter way

def main():
    x = get_int("What's X? ")
    print(f"x is {x}")

def get_int(prompt):
    while True:
        try:
           return int(input(prompt))
        except ValueError:
            pass
main()
























