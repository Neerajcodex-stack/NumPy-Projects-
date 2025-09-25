
# ✅ What are Relational Operators?

# Relational operators are used to compare two values and return a Boolean result:
# 👉 Either True or False
# we can use < , > , = , <= , >= , etc


import numpy as np
# lets take an example
a1  = np.arange(12).reshape(3,4)
a2  = np.arange(12,24).reshape(3,4)


a = a1 > 5   #are every number is greater than 5???? randomly numbeer liya hai 5
print(a)


# output 
# [[False False False False]
#  [False False  True  True]
#  [ True  True  True  True]]

# we can use < , > , = , <= , >= , etc