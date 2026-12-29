#Regular Expressions

# email = input("what's your email? ").strip()

# if "@" in email and "." in email:
#     print("Valid")
# else:
#     print("Invalid")


# email = input("what's your email? ").strip()

# username, domain = email.split("@")

#re
#re.search(pattern, string, flags=0)


import re

email = input("what's your email? ").strip()

if re.search(r"^(\w)+@(\w)+\.(com|edu|org|net)$", email):
    print("Valid")
else:
    print("Invalid")
