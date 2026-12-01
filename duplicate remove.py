numbers = [10, 20, 10, 30, 20, 40, 30]
new=[]
for num in numbers:
    if num not in new:
        new.append(num)
print(new)


numbers = [10, -5, 20, -8, 0, 15, -3]
pos=[]
neg=[]
for num in numbers:
     if num>0:
          pos.append(num)
     else:
          neg.append(num)
print("positive:",pos)
print("negative:",neg)

#second smallest number
numbers = [10, 50, 30, 80, 60]
numbers.sort()
print("second smallest number",numbers[1])

#squares of only even numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
result=[num**2 for num in numbers if num%2==0]
print(result)

#list comprehension to extract all numbers divisible by 5
numbers = [10, 12, 15, 18, 20, 23, 25, 30]
result=[num for num in numbers if num%5==0]
print(result)