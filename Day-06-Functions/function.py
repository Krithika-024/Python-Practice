def function_name(student):
    print("My name is",student)
function_name("priya")

#Create a function called multiply that accepts two numbers and prints their multiplication result.
def multiply(a,b):
    print(a*b)
multiply(5,4)

#Create a function called check_age() that accepts an age
def age_check(age):
    if age>18:
        print("Eligible to vote")
    else:
        print("Not eligible to vote")
age_check(20)
age_check(16)
#Create a function called multiplication_table(num) that prints the multiplication table of the given number from 1 to 5.
def multiplication_table(num):
    for i in range(1,6):
        print(num,"x",i,"=",num*i)
  
multiplication_table(7)

#functions with lists
def calculate_sum(totals):
    total=0
    for num in totals:
        total=total+num
    print(total)
calculate_sum([10,20,30,40,50])
#f2
def find_largest(numbers):
    large=numbers[0]
    for num in numbers:
        if num>large:
            large=num
    print(large)
find_largest ( [12, 45, 23, 67, 34, 89, 10])

#count_even()
def count_even(numbers):
    count=0
    for num in numbers:
        if num%2==0:
            count=count+1
    print(count)
count_even([10, 15, 20, 25, 30, 35, 40])
#small
def find_smallest(numbers):
    small=numbers[0]
    for num in numbers:
        if num<small:
            small=num
    print(small)
find_smallest([45, 12, 67, 8, 34, 2, 19])


