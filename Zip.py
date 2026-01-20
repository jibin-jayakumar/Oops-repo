# 1. Create a dictionary mapping student names to their grades using zip().

# s=["Rohan","Sam","Anu","Hari"]
# m=[78,69,82,74,]
# d=dict(zip(s,m))
# print(d)


# Combine two lists of numbers using zip() and calculate their sum.

# n1=[2,4,1,7]
# n2=[6,1,3,4]
# s=0
# for x,y in zip(n1,n2):
#     t=x+y
#     s=s+t
# print(s)    


name=["Rohan","Sam","Anu","Hari"]
mark=[78,69,82,74,]
age=[22,24,21,23]
z=list(zip(name,mark,age))
print("Zipped data :\n")
print(list(z))
print()
# unzipped
name_unzipped,mark_unzipped,age_unzipped=zip(*z)
print("Name :",name_unzipped)
print("Age :",age_unzipped)
print("Mark :",mark_unzipped)


# name = ["Rohan", "Sam", "Anu", "Hari"]
# mark = [78, 69, 82, 74]
# age = [22, 24, 21, 23]

# # Store the zipped data as a list
# zipped_list = list(zip(name, mark, age))
# print("Zipped data:", zipped_list)

# # Now unzip from the list
# name_unzipped, mark_unzipped, age_unzipped = zip(*zipped_list)
# print("Name :", name_unzipped)
# print("Mark :", mark_unzipped)
# print("Age :", age_unzipped)