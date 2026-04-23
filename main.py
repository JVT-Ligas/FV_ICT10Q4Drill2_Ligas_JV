# Numerical Python and Matplotlib
from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
   document.getElementById('output').innerHTML = " "


   boxes = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
   sold_boxes = np.array([2, 2, 3, 4, 5, 2, 3])
   sample_graph = plt.plot(boxes, sold_boxes)
   plt.show(sample_graph)

 
   plt.title("Shoes Sold")  # adding the graph title
   plt.xlabel("Days")  # adding the x label
   plt.ylabel("Number of Boxes")  # adding the y label