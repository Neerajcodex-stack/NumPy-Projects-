# # dot product jo humne class 11 mai pada iske anusar phle wale number ka row aur dusre wale digit ka column apas mai match hona chiye 

# # (1 , 2) and (2 , 1)

# # here 1 is matching with 1 and 2 is matchin with 2 so it can be dot product 

# # but!!!!

# # (1 , 2) and (1 , 2 ) 
# # can not be matching bcz 1 is macthing with 2 and 2 is matching bwith 1 so it can not be dot product



# '''✅ Dot Product – Class 11 Definition (Matrix Multiplication)

# 👉 Dot Product of two matrices is defined when:
# 	•	The number of columns of the first matrix = number of rows of the second matrix.

# For example:
# 	•	Matrix A: shape (1, 2) → 1 row, 2 columns → [1, 2]
# 	•	Matrix B: shape (2, 1) → 2 rows, 1 column → [[3], [4]]

# These two can be multiplied as:
# [1, 2] . [[3], [4]] → 1×3 + 2×4 = 3 + 8 = 11

# ⸻

# ✅ What about (1, 2) and (1, 2)?
# 	•	Matrix A: shape (1, 2) → [1, 2]
# 	•	Matrix B: shape (1, 2) → [3, 4]

# ❌ This cannot be multiplied by matrix multiplication rule, because:
# 	•	Columns of A = 2
# 	•	Rows of B = 1 → Not matching → Matrix multiplication is not valid here.'''\


import numpy as np
# lets take an exsmaple
a2  = np.arange(12).reshape(3,4)
a3  = np.arange(12,24).reshape(4,3)

a = np.dot(a2,a3)
print(a)     

# # output gives bcz one was (3,4) and another was (4,3) and if i cange it it may cause error 
# [[114 120 126]
#  [378 400 422]
#  [642 680 718]]