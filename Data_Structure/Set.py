#Set is a built-in data type that Store Unique values

#Create set
my_set={10,20,25,40,}
print(my_set)

#Define set Constractor

my_set=set([10,20,50,98])
print(my_set)

#empty set
Empty=set()
print(Empty)
#Add value in a set
my_set.add(19)
print(my_set)


#Update set
my_set={23,40,40,100,300}
my_set.update("w","k")
print("After Updated set :",my_set)


#remove()
sample_set={10,20,25,40,20}
sample_set.remove(25)
print(sample_set) #Remove Sample
# sample_set.remove(2)
# print(sample_set) #Showing Key Error

#Using discard
sample_set.discard(5)
print(sample_set) #Return Set

#Using pop()
a1={10,30,40}
a1.pop()
print(a1)


#using Union (Return two Combine set)
b1={10,34,50}
b2={"apple","banana"}
print(b1.union(b2))

b3={20,56,78,10}
print(b1.union(b3))

#intersection(Return common elements)
print(b1.intersection(b3))

