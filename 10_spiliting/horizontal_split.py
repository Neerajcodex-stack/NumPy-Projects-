# spliting was just opposite of stacking bich se kaatb deta hai

import numpy as np

a4 = np.arange(12).reshape(3,4)





a = np.hsplit(a4,2)  # here was meaning of code a4 is used to identify which one i want to split and 2 is for how many split i want
print(a)                                                           

'''[[ 0  1  2  3]                                         [array([[0, 1]
 [ 4  5  6  7]   = =  == =   after split == = ===>>>   [4, 5],          
 [ 8  9 10 11]]                                        [8, 9]]),       
                                                     
                                                            2

                                                       array([[ 2,  3], 
                                                       [ 6,  7],       
                                                       [10, 11]])]  ''' 