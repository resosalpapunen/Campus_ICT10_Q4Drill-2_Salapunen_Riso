#import numpy as np
#NUMPY
#arrays 

# 1D array
#a = np.array([1,2,3])
#
# 2D array
#b = np.array([[1,2],[1,3]])

# 3D 
#c = np.array([[[1,2],[3,4]]])

#mathematical operations
#a = np.array([1,3,5])
#b = np.array([4,8,7])

#a1 = [1,2,3]
#b1 = [4,5,8]

#print(a * b)

#mathematical functions
#a = np.array([[[1,4] , [3,8]]])

#print(np.min(a))
#print(np.max(a))
#print(np.mean(a))
#print(np.sum(a))



# Numerical Python and Matplotlib
from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
   document.getElementById('output').innerHTML = " "


   boxes = np.array(['Week1', 'Week2', 'Week3', 'Week4', 'Week5', 'Week6', 'Week7'])
   sold_boxes = np.array([4, 2, 3, 4, 7, 3, 1])
   sample_graph = plt.plot(boxes, sold_boxes)
   plt.show(sample_graph)

 
   plt.title("Toilets made")  # adding the graph title
   plt.xlabel("Weeks")  # adding the x label
   plt.ylabel("Number of stock ")  # adding the y label