#create Dictionary
#what is dictionary
# A dictionary in python store data in key-value pairs,
# where each key is unique and must be immutable
# Dictionary Create using curly braces {} or dic fuction 

#create a Dictionary
my_dictionary={"name":"Arun","place":"Malappuram","age":"23"}
print(my_dictionary)

#Create a Dictionary using dict Function

my_dict=dict(name="jalal",place="Malappuram",age=20)
print(dict)

print(my_dictionary["name"])
print(my_dict["place"])

print(my_dict.get("addrass","Not Found"))
#Add key value in a dictionary
my_dict["gender"]="Male"
print(my_dict)

#update Dictionary
my_dict["age"]=40
print("After Update Dictionary",my_dict)


#Clear Dictionary
my_dict.clear()
# print("After Clear dict",my_dict)

#Remove specific key-value
my_dictionary.pop("age")
print(my_dictionary)


#del keyword
my_dictionary={"name":"Arun","place":"Malappuram","age":"23"}
# del my_dictionary["name"]
# print("After del keyword using",my_dictionary)
print("Return length",len(my_dictionary))