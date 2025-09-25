import numpy as np

a1 = np.arange(10)
a2 = np.arange(12).reshape(3,4)
a3 = np.arange(8).reshape(2,2,2)
print(a1)


# we already studied this indexing topic in python journey

#                         INDEXING(2 TYPES)

# 1  = POSITIVE INDEXING (LEFT-----RIGHT START FROM 0)

# 2  = NEGATIVE INDEXING (RIGHT------LEFT START FROM -1)

# EXAMPLE WE CAN RUN BE IN 1D 

a = a1[-1]   
print(a)

# ouptut =   9 by giving -1 command it give result from table [0 1 2 3 4 5 6 7 8 9] ......last number

# =======================================================================================


# but it was important to konw here about 2D arrays

print(a2)
     
#                            0  1  2  3....column
   
#                          [[0  1  2  3]       0 row
#                          [ 4  5  6  7]       1 row
#                          [ 8  9  10 11]]     2 row

# 2d mai agr muje koi khde ki 5 nika ke batao kaise nikaloge toh mai commd dunga row aur column ko mai command mai phle batana hai ki konsa row hai fir batna hai konsa column hai location deni hai usse
# 5 nikalna hia toh


# a = ax(loaction of row , location of column)

a = a2[1,1]   # output = 5 1 row ka 1 colum
print(a)

# =======================================================================================

# more intresting was 3D
print(a3)                       #  0   1 column
#  output== = = = = = = = = = = == = >>
#                                    [[[0 1]            |
#                                    [2 3]]             |  2d array number 0

#                                     [4 5]    0row     |  
#                                     [6 7]]]  1row     |   2d array number 1

# we know that all 3D are made from 2d so in 3D we have to give 3 optin in bracket first was in which 2d arry it was existing and then now it was same like 2d we can ask for row and then we ask for column.............

# a = a3[in which 2d array it was located , in which row, in which column]

# lets if i have to result 6 =======

a = a3[1,1,0]  #1 2d array 1 row and o column location
print(a)    # boom output === 6

# similary we can do any one number by formula we can also same do for 4D TO ANY NUMBER D


# for 5 in table

a = a3[1,0,1]
print(a)  # output = 5

