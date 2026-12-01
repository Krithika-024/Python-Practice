word=input("Enter a string:")
word=word.lower()
reverse=word[::-1]
if(word==reverse):
    print("Palindrome")
else:
    print("Not a palindrome")