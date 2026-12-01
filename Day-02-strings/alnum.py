string=input("Enter a string:")
result=""
for ch in string:
    if (ch.isalnum()):
        result=result+ch
print(result)
    