# Libraries
# Modules (Its a librariry)

import random  # by using import i'm calling every function of random

coin = random.choice(["heads", "tails"])

print(coin)


from random import choice  #now  i just called choice functionf from random module

coin = choice(["heads", "tails"])  # now i dont need to call random everytime ...i just can call choice

print(coin)



import random

# number = random.randint(1, 10)
# print(number)

cards = ["jack", "queen", "king"]
random.shuffle(cards)
for card in cards: 
  #by using loop here i will get the list one after one(it will not return in a list)
    print(card  )   


import statistics

print(statistics.mean([100, 90, 60])) 



import sys

# Check for errors
if len(sys.argv) <  2:
    print("Too few arguments")
elif len(sys.argv) > 2:
    print("Too many arguments")
else:
    print(f"Hello, my name is {sys.argv[1]}")    



import sys

# Check for errors
if len(sys.argv) <  2:
    sys.exit("Too few arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many arguments")

print(f"Hello, my name is {sys.argv[1]}")    



import sys

# Check for errors
if len(sys.argv) <  2:
    sys.exit("Too few arguments")

for arg in sys.argv[1:]:
    print(f"Hello, my name is {arg}") 




import cowsay
""" i installed cowsay with terminal using pip install cowsay"""
""" if i wanna delete cowsay pakage im gonna write pip uninstall cowsay in terminal"""
import sys

if len(sys.argv) == 2:
    cowsay.trex(f"hello {sys.argv[1]}")
    cowsay.cow(f"hello {sys.argv[1]}")


# taking info from other api and use them
import json
import requests
import sys

if len(sys.argv) !=2:
    sys.exit()

response = requests.get(f"http://itunes.apple.com/search?entity=song&limit=50&term={sys.argv[1]}")

# print(json.dumps(response.json(), indent= 2))
o = response.json()
for result in o["results"]:
    print(f"{result["trackName"],result["trackId"]}")



# Make my own module
""" i made my own funtion in a file then i called hello or goodbye from another file"""
"""i write this programme on prac1.py file"""
def main():
    hello("world")
    goodbye("world")

def hello(name):
    print(f"hello, {name}")

def goodbye(name):
    print(f"goodbye, {name}")

""" i use __name__ bcz if i hadnt use this then if i call hello from this file then the main() programme is being called"""
if __name__ == "__main__":
    main()



import sys

"""i called prac1 and import hello(these function used to be in prac1.py file and by calling them i got access on these)"""
from prac1 import hello

if len(sys.argv) == 2:
    hello(sys.argv[1])

from prac1 import goodbye

if len(sys.argv) == 2:
    goodbye(sys.argv[1])



