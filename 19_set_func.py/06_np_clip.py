
import numpy as np
a = np.random.randint(1,100,15)   # 1d

print(a)



'''✅ What it does (Simply):

👉 Keeps values inside a range.
👉 If a value is too small, it becomes the minimum.
👉 If too big, it becomes the maximum.

⸻
'''


a1 = np.clip(a, a_min = 25 , a_max = 75)
print(a1)

# [72 78 64 35 70 22 85 47 95 47 97 45 47 35 64]
# [72 75 64 35 70 25 75 47 75 47 75 45 47 35 64] replace all the greter tahn 75 number with 75 and min be from 25