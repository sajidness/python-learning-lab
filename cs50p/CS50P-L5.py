# Testing my own code


def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))


def square(n):
    return n + n #( here i made a bug by using + not *)

if __name__ == "__main__":
    main()
#This code(function) was written in prac2 file thats why i importaed it from prac 2 and test my code    



""" Here im testing my past function or code by writing all these line of code"""
from prac2 import square

def main():
    test_square()

def test_square():
    try:
        assert square(2) == 4     # assert keyword is mostly using for debugging and testing tool to verify that a specific condition is True during excution
    except AssertionError:
        print("2 squared was not 4")
    try:   
        assert square(3) == 9
    except AssertionError:
        print("3 squared was not 9")
    try:
        assert square(-2) == 4
    except AssertionError:
        print("-2 squared was not 4")
    try:
        assert square(-3) == 9
    except AssertionError:
        print("-3 squared was not 9")
    try:
        assert square(0) == 0
    except AssertionError:
        print("0 squared was not 0")



if __name__ == "__main__":
    main()


"""rather than writing all these code by myself i can use third party library called pytest to test my code"""

from prac2 import square

def test_square():
    assert square(2) == 4
    assert square(3) == 9
    assert square(-2) == 4
    assert square(-3) == 9
    assert square(0) == 0
"""now i need to write python -m pytest CS50P-L5.py it will test my code automatically"""


from prac2 import square

def test_positive():
    assert square(2) == 4
    assert square(3) == 9


def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9



def test_zero():
    assert square(0) == 0
