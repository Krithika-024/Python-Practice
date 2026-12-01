list=['apple','banana','grapes','cherry']
list.append('orange')
list.remove('banana')
print(list)


#using for loop to visit each number
number=[5,10,15,20,25]
res=[]
for num in number:
    if num>10:
        res.append(num)
print("numbers",res)

#sum of all numbers in a list.
numbers = [10, 20, 30, 40, 50]
total=0
for num in numbers:
    total=total+num
print("Total",total)

#largest number using a for loop.
numbers = [10, 20, 30, 40, 50]
largest=numbers[0]
for num in numbers:
    if num>largest:
        largest=num
print("large",largest)

#smallest number using a for loop.
numbers = [25, 8, 42, 3, 15]
smallest=numbers[0]
for num in numbers:
    if num<smallest:
        smallest=num
print("small",smallest)


#count how many even numbers are present in this list:
numbers = [10, 15, 20, 25, 30, 35, 40]
count=0
for num in numbers:
    if(num%2==0):
        print("even",num)
        count=count+1
print("even count",count)

#odd nos
numbers = [10, 15, 20, 25, 30, 35, 40]
count=0
for num in numbers:
    if(num%2!=0):
        print("odd",num)
        count=count+1
print("odd count",count)

#using in operator
numbers = [10, 20, 30, 40, 50]
search=int(input("Enter a search element:"))
if search not in numbers:
        print("Number not found:",search)
else:
        print("Number found:",search)

#remove duplicates
numbers = [10, 20, 10, 30, 20, 40, 30]
new=[]
for num in numbers:
    if num not in new:
        new.append(num)
print(new)

#Separate positive and negative numbers
numbers = [10, -5, 20, -8, 0, 15, -3]
pos=[]
neg=[]
for num in numbers:
     if num>0:
          pos.append(num)
     else:
          neg.append(num)
print(pos)
print(neg)

     
