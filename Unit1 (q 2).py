
import string

text = input("Enter paragraph: ")
password = input("Enter password: ")

words = text.split()

print("\nWords:", len(words))
print("Sentences:", sum(text.count(x) for x in ".!?"))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special:", sum(c in string.punctuation for c in text))
print("Spaces:", text.count(" "))

print("Palindrome words:", [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()])
print("Reversed words:", [w[::-1] for w in words])

print("Masked preview:", text[:3] + "*" * max(0, len(text)-6) + text[-3:] if len(text) > 6 else "*" * len(text))

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(c in string.punctuation for c in password),
    " " not in password
]

print("\nPassword score:", sum(rules), "/ 5")
print("Strong password" if all(rules) else "Weak password")
