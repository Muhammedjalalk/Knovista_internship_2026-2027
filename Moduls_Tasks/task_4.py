#String Coding Challenge

#  Reverse a string without using built-in methods.

a=(input("Please Enter a String :")) #input a string
reverse="" #Store Reverse value
for char in a:
    reverse=char+reverse
    
print("Reverse of String :",reverse)

# # #slicing use Reverse
b=input("Enter a String : ")
print("Reverse using slicing",b[::-1])

# # TASK 2: Count the number of vowels in a string.
sample=input("Please input a String :")
count=0
for char in sample:
    if char in "a,e,i,o,u,A,E,i,O,U":
        count+=1
print("Total no. Vowles",count)

# TASK 3: Check if a string is a palindrome.
a=input("Enter a String")
reverse=a[::-1]
if a==reverse:
    print(True)
else:
    print(False)


# # or 

a=input("Enter a String :")
reverse=""
for char in a:
    reverse=char+reverse

if a==reverse:
    print(True)

else:
    print(False)


# TASK 4: Remove all spaces from a string. Input: "Python is fun"
n=input("Enter a string :")
s=n.replace(" ","")
print("After Remove Space",s)

        
#  TASK 5: Swap the case of each character.
a="PyThOn"
z=(a.swapcase())
print("After Swap",z)

# TASK 6: Replace all vowels with a *.
d="hello"
m=""
for char in d:
    if char in "aeiouAEIOU":
        m+="*"
    else:
        m+=char
print(m)


# TASK 7: Reverse each word in a sentence.
r=input("Enter a Sentance :")
words=r.split()
reverse=""
for word in words:
    reverse=word[::-1]+" "+reverse
print(reverse) #Normal Print
print(reverse.strip()) #Remove unwanted space


# TASK 8: Find the longest word in a sentence.
r=input("Enter a Sentance:")
words=r.split()
longest=""
for word in words:
    if len(word)>len(longest):
        longest=word
print("Longest Word is ",longest)


#TASK 9: Remove duplicate words from a sentence.
t=input('Enter a sentance  :')
unique=[]
words=t.split()
for word in words:
    if word  not in unique:
        unique.append(word)
result=" ".join(unique)
print(result)








