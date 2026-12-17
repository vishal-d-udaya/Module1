# Module 1 - Question 3: Datatypes - Character Literals
ch = input("Enter a single character: ")[:1]

print("Character          :", ch)
print("Type               :", type(ch))
print("ASCII/Unicode value:", ord(ch))
print("Is alphabet        :", ch.isalpha())
print("Is digit           :", ch.isdigit())
print("Uppercase          :", ch.upper())
print("Lowercase          :", ch.lower())
print("Escape characters  : Tab=[\t] Backslash=[\\] Quote=[\'] DoubleQuote=[\"]")
