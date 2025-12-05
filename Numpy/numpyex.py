import numpy as np
import sys
sys.path.append(\'\C:\Users\mahesh\Documents\python programs\math_operation.py')
from math_operation import add as my
b=my(5,5)
print(b)
rando= np.random.randint(7)
print(rando)
a=np.array(['u',7 , 7.9])
print(a)
a1=np.array([2,3,4])
print(a1)
a2=np.array([2.9,3.8,4])
print(a2)
#Three dimensional array
a3=np.array([[[1,8,9],[4,5,6]],[[5,7,7],[7,5,5]]])
print(a3)
#finding value
find=a3.eye()

