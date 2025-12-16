import numpy as num

# arr1 = num.array([1,2,3,4,5],dtype='int8')
# arr2 = num.array(['hi','bye','b'],dtype = '<U5')
# print(arr1[1:6])
# print(arr1.dtype)
# print(arr2.dtype)

#converting the data type of the array element from 1 to other and along wwith explicitly mentionion the data size of the every element in the array 
# a = num.array([1.1,2.2,3.5,0])
# n = a.astype('int8')
# print(n)
# print(n.dtype)

#copying the array from one variable to another 
# b = num.array([1,2,3,4,5])
# x = b.copy()
# b[0] = 32
# print(b)
# print(x)

# b = num.array([1,2,3,4,5])
# x = b.view()
# b[0] = 32
# print(b)
# print(x)

# n = num.array([1,34,5,3,12,6,8,3,7,9,1,0])

# x = n.reshape(4,3)
# print(x)

a = num.arange(0,4).reshape(2,2)
print(a[1,:])