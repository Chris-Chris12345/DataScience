#Machine learning is a branch of AI where computers learn through patterns from data.
#Exemple: The computer has recognized "dog" in a picture
#Images + Rules -> Computer -> Prediction

#Numpy is a library which helps in fast numerical computing

import numpy as np
"""
lis = [167,542,297,634,861]
lis = np.array([167,542,297,634,861])

print(lis)

print(lis.shape)#Shape of the matrix
print(lis.size)#Number of values
print(lis.ndim)#Dimension of the matrix

arr = np.array([
    [142,379,465],
    [852,761,951]
])

print(arr.shape)
print(arr.size)
print(arr.ndim)

print(arr[1])
print(arr[1,1])
print(arr[-1:])

print(arr + 5)
print(arr - 3)
print(arr * 2)"""

arr = np.array([
    [142,379,465],
    [852,761,951],
    [654,267,634]
])

print(np.mean(arr))
print(np.mean(arr,axis=0))
print(np.mean(arr,axis=1))

#Axis 0 collumn wise operation
#Axis 1 row wise operation

print(np.max(arr))
print(np.min(arr))
print(np.sum(arr))
print(np.median(arr))

print(np.sort(arr))
print(np.argmax(arr))
print(np.argmin(arr))