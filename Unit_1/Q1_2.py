# Name: Shailesh Kumar Gupta
# Roll Number: RU-25-11326
# Unit: 1
# Question Number: 1.2

import re

t = input("Enter paragraph: ")
p = input("Enter password: ")
w = re.findall(r'\b\w+\b', t)

print("Words:", len(w))
print("Sentences:", len([s for s in re.split(r'[.!?]+', t) if s.strip()]))
print("Uppercase:", sum(c.isupper() for c in t))
print("Lowercase:", sum(c.islower() for c in t))
print("Digits:", sum(c.isdigit() for c in t))
print("Spaces:", sum(c.isspace() for c in t))
print("Symbols:", sum(not c.isalnum() and not c.isspace() for c in t))
print("Palindromes:", [x for x in w if x.isalpha() and x.lower() == x.lower()[::-1]])
print("Reversed words:", [x[::-1] for x in w])
print("Masked:", re.sub(r'\S+@\S+|\b\d{10}\b',
      lambda m: m[0][:2] + '*' * (len(m[0])-2), t))

rules = [
    len(p) >= 10,
    any(c.isupper() for c in p) and any(c.islower() for c in p),
    any(c.isdigit() for c in p),
    any(not c.isalnum() and not c.isspace() for c in p),
    not any(c.isspace() for c in p)
]

print("Password Strength:", sum(rules), "/ 5")
