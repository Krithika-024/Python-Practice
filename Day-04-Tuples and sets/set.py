set={10, 20, 30, 20, 40, 10, 50}
print(set)
set.add(60)
set.remove(30)
print(set)
print(len(set))

#tuple exercise.
numbers=(1,2,3,4,5)
total=0
for num in numbers:
    total=total+num
print(total)

#largest no without using max
numbers = (12, 45, 23, 67, 34, 89, 10)
large=numbers[0]
for num in numbers:
    if num>large:
        large=num
print("Large",large)

#converting tuple into list
fruits = ("apple", "banana", "mango")
new=list(fruits)
new.append(50)
print(new)
 
#converting list into tuple
colors = ["red", "blue", "green"]
new=tuple(colors)
print(new)

#Use set comprehension to create a set containing only odd numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd={num for num in numbers if num%2==1}
print(odd)

#Use set comprehension to create a set containing the cube of each number.
numbers = [2, 3, 4, 5, 6]
cube={num**3 for num in numbers}
print(cube)

#Create a set containing the squares of only even numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even={num**2 for num in numbers if num%2==0}
print(even)

