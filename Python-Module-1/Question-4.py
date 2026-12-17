# Module 1 - Question 4: Datatypes - Complex Number
real1 = float(input("Enter real part of first number: "))
imag1 = float(input("Enter imaginary part of first number: "))
real2 = float(input("Enter real part of second number: "))
imag2 = float(input("Enter imaginary part of second number: "))

c1 = complex(real1, imag1)
c2 = complex(real2, imag2)

print("First number :", c1)
print("Second number:", c2)
print("Sum          :", c1 + c2)
print("Difference   :", c1 - c2)
print("Product      :", c1 * c2)
if c2 != 0:
    print("Quotient     :", c1 / c2)
print("Real part of first     :", c1.real)
print("Imaginary part of first:", c1.imag)
print("Conjugate of first     :", c1.conjugate())
print("Magnitude of first     :", abs(c1))
