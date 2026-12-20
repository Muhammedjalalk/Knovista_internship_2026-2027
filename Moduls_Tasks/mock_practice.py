#Count vowels 

word="Python programming"
count=0
for char in word:
    if char in "aeiou":
        count+=1
print("Total Vowels",count)



numbers=[10,20,10,30,20,40]
uniuqe=[]
for num in numbers:
    if num not in uniuqe:
        uniuqe.append(num)
print(uniuqe)


