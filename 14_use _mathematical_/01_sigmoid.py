import numpy as np
# we know some of them sum sub div mul are built in directly in numpy but if we want another non built in function we can what to do.....
# a = np.arange(10)

# sigmoid   formula (σ(x) = 1 / (1 + e^(-x)))
#  lets we are creating a function called sigmoid

import numpy as np

def sigmoid(array):            # actually we are writing a formula of sigmoid in my code and then it give me a result: we have to make an function because sigmoid was not a built in function in numpy (σ(x) = 1 / (1 + e^(-x)))
    return 1 / (1 + np.exp(-array))

a = np.arange(10)
result = sigmoid(a)
print(result)

# # output            [0.5 0.73105858 0.88079708 0.95257413 0.98201379 0.99330715
#                     0.99752738 0.99908895 0.99966465 0.99987661]
