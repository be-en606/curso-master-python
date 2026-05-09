from decimal import Decimal, getcontext
age = 30 
big_int = 123431153153531
decimal = 3.1415

print(age)
print(type(age))
print(big_int)
print(type(big_int))
print(decimal)
print(type(decimal))

number_complex = 2 + 3j
print(type(number_complex))

getcontext().prec = 10
num1 = Decimal('20.2323232')
num2 = Decimal('2.1')
result = num1 + num2
print(result)

number = 42
decimal_number = float(number)
integer_number = int(3,1415)
print(decimal_number)
print(integer_number)