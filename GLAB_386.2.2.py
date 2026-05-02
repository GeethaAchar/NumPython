import numpy as np

python_list = [1, 2, 3,4,5] 
numpy_array = np.array(python_list)
print(numpy_array)

# Shape
shape = numpy_array.shape
print(f'The shape of the array: {shape}')

# Size
size = numpy_array.size
print(f'Number of elements in the array: {size}') # or print(size)

# Data type
dtype = numpy_array.dtype
print(f'The data type of the array: {dtype}')

#Arithmetic operations

arr1=np.array([10,20,30,40])
arr2=np.array([2,4,6,8])
Addition=arr1+arr2
print(Addition)
Subtraction=arr1-arr2
print(Subtraction)
Multiplication=arr1*arr2
print(Multiplication)
Division=arr1/arr2
print(Division)
Division=arr1//arr2
print(Division)

#Aggregrate Fuctions
#variance, sum,Mean(avg),Median,Standard Deviation,Variance,min,max

data = np.array([85,90,78,92,88,85,95])
print(np.mean(data))
print(np.median(data))
print(np.std(data))
print(np.var(data)) 
print(np.min(data))
print(np.max(data))     
print(np.max(data)-np.min(data))

#Indexing and Slicing

arr=np.array([10,20,30,40,50])
sliced_arr=arr[1:4]
print(sliced_arr)
index_condition= arr>30
print(index_condition)
print(arr[index_condition])
combined_result=arr[1:4][arr[1:4]>30]
print(combined_result)


temperature_data = np.array([22.3, 23.1, 24.5, 25.8, 
23.6, 26.7, 27.9, 29.2, 30.5, 24.7, 23.4, 
22.1, 25.3, 26.4, 28.7, 29.8, 31.2, 32.4, 30.7, 
29.5, 27.8, 26.6, 23.9, 22.5, 24.1, 25.7, 27.3, 29.6,
 31.0, 33.1, 31.9])

print(np.mean(temperature_data)) 
print(np.median(temperature_data))
print(np.std(temperature_data))
print(np.var(temperature_data))
print(np.min(temperature_data))
print(np.max(temperature_data))
print(np.max(temperature_data)-np.min(temperature_data))
temp_in_fahrenheit = (temperature_data * 9/5) + 32
print(temp_in_fahrenheit)

hot_days=temperature_data[temperature_data>30]
print(hot_days)
print('Number of hot days:', len(hot_days))

base_temp=20
cooling_degrees_total=np.sum(np.max(temperature_data-base_temp),0)
print(cooling_degrees_total)