# if False :
#     print ("hello how are you")

# age = int(input("please tell your age:- "))

# if age >= 18:
#     print("hello brother you can vote")
# else:
#     print("hello borther you cannot vote")

# rupees = int(input("give money -"))

# if rupees == 10:
#     print("I will buy chocobar")
# elif rupees == 50:
#     print("I will have manchurian")
# elif rupees == 100:
#     print("I will go mcd")
# elif rupees == 500:
#     print("i will buy peanut butter")
# else:
#     print("bhookha rahunga")


# num1 = int(input("please give me first number :- "))
# num2 = int(input("please give me second number :- "))

# if num1 > num2 :
#     print(f"{num1} is greater than {num2}")
# elif num2 > num1 :
#     print(f"{num2} is greater than {num1}")
# else:
#     print("both the numbers are equal")

# print(ord("h"))
# print(ord("H"))

# print("hello" > "Hello")

# gen = input("please tell your gender in (M or F) :-")

# if gen == "M" or gen == "m":
#     print("hello sir")
# elif gen == "F" or gen == "f":
#     print("hello mam")
# else :
#     print("others")


# a = int(input("please tell your number :- "))

# if a % 2 == 0:
#     print("even number")
# else:
#     print("the number is odd")



# name = input("please tell your name :-")
# age = int(input("tell your age :-"))

# if age >= 18:
#     print(f"hello {name} you are a valid voter")
# else :
#     print(f"hello {name} you can vote after {18 - age} years")




year = int(input("please tell your year"))

if year % 100 == 0 and year %400 ==0:
    print("leap year")
elif year % 4 ==0:
    print("leap year")
else:
    print("not a leap year")