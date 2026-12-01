sentence=input("Enter a word:")
lower=sentence.lower()
print(lower)
count=lower.count("a")
print(count)
reverse=sentence[::-1]
print(reverse)
if "python" in lower:
    print(True)
else:
    print(False)
