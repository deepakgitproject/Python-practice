import tensorflow as tf
from tensorflow import keras
import matplotlib.pyplot as plt

#import matplotlib inline  # Only needed in Jupyter notebooks
import numpy as np  

((x_train, y_train), (x_test, y_test)) = keras.datasets.mnist.load_data()

print(len(x_train))
print(len(x_test))
