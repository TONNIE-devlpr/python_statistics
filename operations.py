from collections import Counter
from statistics import median

dataset=[1,3,2,4,5,3,4,4]
start=0
#mean calculation by use for loop
for data in dataset:
   start=start+data
print(f'sum of all dataset is {start}')
mean=start/len(dataset)
print(f'mean of dataset is {mean}')

#mode calculation by use key keyword
data=Counter(dataset)
print(data)
mode=max(dataset,key=dataset.count)
print(f"the mode of data is {mode}")

#median calculation by use median keyword
medi=median(dataset)
print(f'the median of dataset is {medi}')





