# Module 1 - Question 5: Datatypes - String Literals
s = input("Enter a string: ")

print("String          :", s)
print("Length          :", len(s))
print("Uppercase       :", s.upper())
print("Lowercase       :", s.lower())
print("Reversed        :", s[::-1])
print("First character :", s[0] if s else "")
print("Last character  :", s[-1] if s else "")
print("Is palindrome   :", s.lower() == s.lower()[::-1])
print("Single quotes   :", 'Python')
print("Double quotes   :", "Python")
print("Multi-line      :", """Line 1
Line 2""")
