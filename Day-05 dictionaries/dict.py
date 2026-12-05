#Create a dictionary containing numbers and their cubes
numbers = [2, 3, 4, 5]
new={num:num**3 for num in  numbers}
print(new)
#squares
numbers = [1, 2, 3, 4, 5]
squares={num:num**2 for num in numbers}
print(squares)

#Create a dictionary containing student names and marks:
marks = {"Arun": 85, "Priya": 92, "Rahul": 78}
cond={name:mark for name,mark in marks.items() if mark>80}
print(cond)

#Update Priya's age to 21 and add a new key "city" with the value
student = {"name": "Priya", "age": 20, "course": "Python"}
student["age"]=21
student["city"]="Chennai"
student["course"]="Java"
print(student)