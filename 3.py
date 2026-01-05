# my_tuple =  [2,3,32,22,43,25,87,45,9,34]
# son
# son1
# for n in my_tuple:
#     if son<1 || 100>son :
#         juft+=n
#     else:
#         toq+=n
# print("eng katta son", )
# print("eng kichik son", )


import os
os.system("cls")
List=['apple', 5, True, 'apple', 'banana', 'google', 5, 'banana', False, 'banana']
print(List)
print(List[0])
print(List[1])
print(List[3])





import os
os.system("cls")
List1=['friend', 'family', 'home', 'office', 'son']
List2=['wife', 'husband', 'friend', 'home', 'game', 'office']
print (List1.index())
print (List2.index())
# 0.2.3




lst = ['apple', 5, True, 'apple', 'banana', 'google', 5, 'banana', False, 'banana']
for element in lst:
    if lst.count(element) >= 2:  
        print(element)
