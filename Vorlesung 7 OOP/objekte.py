# class str --> Call by Value

my_string1 = "Hi"
my_string2 = my_string1
my_string1 += " students"

    
print(my_string2) 
print(my_string1.upper()) 


# class list --> Call by Reference
numbers_list1 = [2, 3, 4]
numbers_list2 = numbers_list1
numbers_list1.append(5)

print(type(numbers_list2))
print(id(numbers_list1))
print(id(numbers_list2))

#print(numbers_list2) 
#print(numbers_list1) 














'''

print(id(numbers_list1))
print(type(numbers_list1))
print(numbers_list1)


print(id(my_string1))
print(type(my_string1))
print(my_string1.upper())


'''
