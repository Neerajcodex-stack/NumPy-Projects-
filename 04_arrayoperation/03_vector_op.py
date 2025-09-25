
import numpy as np
# lets take an example
a1  = np.arange(12).reshape(3,4)
a2  = np.arange(12,24).reshape(3,4)

# vector operation are when jab hum 2 numpy arrys ke upper hum koi oerator use kre
# same we can perform it for all the opertaors (+ , - , / , *)

print(a1 + a2)   # numpy making !!! work easy
print(a1 - a2) #etc.......

# output 😱😱😱😱😱😱😱😱😱😱
# [[12 14 16 18]
#  [20 22 24 26]
#  [28 30 32 34]]

# for print(a1-a2)
# [[-12 -12 -12 -12]
#  [-12 -12 -12 -12]
#  [-12 -12 -12 -12]]

