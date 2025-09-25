import numpy as np
# lets take an exsmaple
a1  = np.arange(12).reshape(3,4)
a2  = np.arange(12,24).reshape(3,4)
print(a1)

# these are simple functioning coammd which give the maximum number minnimun number sumission ,  product etc...........



a = np.max(a1)       # all array mai sbse bda number
print(a)



a = np.min(a1)       # all array mai sbse chota number 
print(a)


a = np.prod(a1)     # all array product
print(a)

a = np.sum(a1)     # all array sum
print(a)


# mai nhi chata pure dono arry se min max prod sum nikala but agr mai chta hu ki mai har row se niaklu max min sum prod..... toh mai use krunga yeeeeeee.....

#point to be noted was ☺️💕☺️💕☺️💕☺️💕☺️💕☺️💕☺️💕

# axis = 0  # used to we want about column ☺️💕

# axis = 1  we want to know about row ☺️💕


b = np.max(a1,axis = 1)
print(b)                                   # we can match data result from orignial table
#                                          [[ 0  1  2  3]
#                                          [  4  5  6  7]
#                                          [ 8  9 10  11]]
b = np.max(a1,axis = 0)
print(b)

#output
# [ 3  7 11] for b = np.max(a1,axis = 1)

# [ 8  9 10 11] b = np.max(a1,axis = 0)