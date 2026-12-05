import numpy as np
import pandas as pd

df = pd.read_csv('input.txt', header=None)

counts = df[0].value_counts()
top = counts.index[:3]
bottom = counts.tail(3).index

#print("Most common IDs:", top)
print("Most three common IDs multiplied together:", top[0]*top[1]*top[2])
print("Least three common IDs multiplied together:", bottom[0]*bottom[1]*bottom[2])