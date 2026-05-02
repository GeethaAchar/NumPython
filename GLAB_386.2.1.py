
from numpy import random

# Random numbers
data =random.rand()
print(data)

data =random.rand(10) # gives us array of random numbers between 0-1
print(data)

# Creates array of random numbers 
# mean of 0 and standard deviation of 1
random_numbers= random.randn(10)
print(random_numbers)   

#
data =random.randn(10)
print(data)
print(data*100)

elements=['a','b','c','d','e','f']
random_sample=random.choice(elements)
print(random_sample)


random.shuffle(elements)
print(elements)

# Define a list of dishes on the menu
menu = [
    "Spaghetti Carbonara",
    "Chicken Alfredo",
    "Margherita Pizza",
    "Cheeseburger",
    "Caesar Salad",
    "Fish and Chips",
    "Pad Thai",
    "Sushi Platter",
    "Vegetable Stir-Fry",
    "Grilled Salmon"
]
def suggest_dish():
    random_dish =random.choice(menu)
    return random_dish

print(suggest_dish()) 

#Arithmetic operations
import numpy as np
arr=np.array([1,2,3,4,5])
print(arr)
sum_arr=arr + 10
print(sum_arr)
sum_arr=arr - 10
print(sum_arr)
sum_arr=arr * 10
print(sum_arr)
sum_arr=arr / 10


#Aggregrate Fuctions
#variance, sum,Mean(avg),Median,Standard Deviation,Variance,min,max

matrix=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(matrix)


reshaped_matrix=matrix.reshape(3,3)
print(reshaped_matrix)

#Sorting,Searching and counting
array= np.array([1,2,3,4,5])
print(array)
print(np.argmin(array))
print(np.argmax(array))

#Lengthof array
newArr=np.array([0,1,2,0,5,0,7,0,8,0,9])
print(np.count_nonzero(newArr))
print(np.count_nonzero(newArr)/len(newArr))

#Concatenation
decade1=np.array([1970, 1980])
decade2=np.array([1990, 2000])
decade3=np.array([2010, 2020])
decades=np.concatenate((decade1, decade2, decade3))
print(decades)  

#Unique
fruitArr =np.array(['apple', 'banana', 'cherry', 'applel', 'banana', 'apple'])   

print(np.unique(fruitArr))  