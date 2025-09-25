# np.cumcum = cumelatiuve sum 


'''✅ Simple Explanation:
	•	Suppose a = [1, 2, 3, 4]
	•	cumsum means:
[1, (1+2)=3, (1+2+3)=6, (1+2+3+4)=10]
So, result: [1, 3, 6, 10]'''




import numpy as np

a = np.random.randint(1,100,15)   # 1d

print(a)


a1 = np.cumsum(a)
print(a1)
#output
# [ 59 151 219 303 305 379 400 460 548 591 593 676 744 802 847]

# for 2 d array 


b = np.random.randint(1,100,24).reshape(6,4)    # 2d 
print(b)


# column 

a2 = np.cumsum(b , axis = 0)
print(a2)
# output
# [[ 24  17  43   7]
#  [ 80  75  81  67]
#  [128 158 177 106]
#  [179 159 276 111]
#  [203 251 322 133]
#  [246 301 390 205]]



# row

a2 = np.cumsum(b , axis = 1)
print(a2)

# # [[  1  34  48 111]
#  [ 21  94 179 238]
#  [ 50  75 163 216]
#  [ 59 155 241 336]
#  [ 59 154 176 201]
#  [ 96 147 210 234]]



