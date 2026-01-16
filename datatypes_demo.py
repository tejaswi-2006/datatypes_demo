# -------------------------------
# Variables
# -------------------------------
int_var = 21          # integer variable
float_var = 4.09      # floating-point variable
str_var = "tejaswi"   # string variable
bool_var = True       # boolean variable

print(type(int_var))
print(type(float_var))
print(type(str_var))
print(type(bool_var))


# -------------------------------
# Arithmetic Operators
# -------------------------------
x = 31
y = 51

print("Addition:", x + y)
print("Subtraction:", y - x)
print("Multiplication:", x * y)
print("Division:", y / x)
print("Modulus:", y % x)
print("Exponentiation:", x ** 2)
print("Floor Division:", y // x)


# -------------------------------
# String to Integer Conversion
# -------------------------------
str_n1 = "123"                  # numeric value stored as a string
int_n1 = int(str_n1)            # converting string to integer to perform mathematical operations
print("Converted number:", int_n1)
print(type(int_n1))             # confirms the value is now an integer


# -------------------------------
# String to Float Conversion
# -------------------------------
str_n2 = "234.0908"             # decimal number stored as a string
float_n1 = float(str_n2)        # converting string to float to handle decimal calculations
print("Converted float number:", float_n1)
print(type(float_n1))           # confirms the value is now a float


# -------------------------------
# Handling Invalid Input using Error Handling
# -------------------------------
str_n3 = "tejaswi"               # non-numeric string that cannot be converted to integer

try:
    int_n2 = int(str_n3)         # attempts to convert string to integer
    print("Converted number:", int_n2)
    print(type(int_n2))
except ValueError:
    # executes when conversion fails due to non-numeric characters
    print("Error: Cannot convert string to integer.")


# -------------------------------
# Concatenating String and Number Properly
# -------------------------------
name = "tejaswi"                 # string value
age = 21                         # integer value

# converting integer to string so it can be concatenated with other strings
print("My name is " + name + " and I am " + str(age) + " years old.")


# -------------------------------
# Demonstrating Dynamic Typing
# -------------------------------
var = 10                         # variable initially stores an integer
print("Initial value:", var)
print(type(var))

var = "tejaswi"                  # variable reassigned to store a string
print("Reassigned value:", var)
print(type(var))

var = 5.67                       # variable reassigned to store a float
print("Reassigned value:", var)
print(type(var))

var = False                      # variable reassigned to store a boolean
print("Reassigned value:", var)
print(type(var))
