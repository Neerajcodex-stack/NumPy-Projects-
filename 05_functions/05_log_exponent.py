# log and exponent can be used by these comamnd
# rarely used



import numpy as np
# lets take an exsmaple
a1  = np.arange(12).reshape(3,4)
a2  = np.arange(12,24).reshape(4,3)


a = np.log(a1)
print(a)

# output logerithms

# a = np.log(a1)
# [[      -inf 0.         0.69314718 1.09861229]
#  [1.38629436 1.60943791 1.79175947 1.94591015]
#  [2.07944154 2.19722458 2.30258509 2.39789527]]


a = np.exp(a1)
print(a)
# output exponent
# [[1.00000000e+00 2.71828183e+00 7.38905610e+00 2.00855369e+01]
#  [5.45981500e+01 1.48413159e+02 4.03428793e+02 1.09663316e+03]
#  [2.98095799e+03 8.10308393e+03 2.20264658e+04 5.98741417e+04]]