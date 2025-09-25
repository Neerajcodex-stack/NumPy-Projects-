import numpy as np

a = np.arange(6).reshape(2,3)
b = np.arange(6,12).reshape(2,3)
print(a,b)

print(a + b)

# same shape it can easily add but in this broadcasting case we could add the different shapes 

# BROADCASTING
'''✅ Definition of Broadcasting (Copyable):

📚 Broadcasting in NumPy is a technique that allows arithmetic operations between arrays of different shapes by automatically expanding the smaller array to match the shape of the larger array, without actually copying the data in memory.

👉 Jab hum do arrays ka operation karte hain (like add, subtract), aur unka size (shape) same nahi hota, NumPy khud-b-khud chhota wala array ko bada wala ke shape ka bana deta hai, taaki operation possible ho jaye
⸻

✅ Simple Rules of Broadcasting (Copyable):
	1.	✅ If arrays have exact same shape → Element-wise operations work normally.
	2.	✅ If shapes are different, NumPy compares dimensions from right to left.
	3.	✅ Two dimensions are compatible when:
	•	They are equal, or
	•	One of them is 1.
	4.	✅ The array with dimension 1 will be stretched to match the other array’s shape during operation.'''




# i am not able to add image scrennshot of the concept but i can dran a rough example structure of it which was the [] was for the number which are already given but the {#} are those numbers which are imaginary formed by the numpy.... actuaally numpy jo hai wo 2 alg shape ko add sub krne ke liye jo dusra number hai jiise add krna hai usme ussi diye hue number ka repeat imagianry number bna deta hai aur usko bhi ussi shape mai le atta hai jasia ki phla wala hai....

'''
EX = 1
    1 X 3               1 X 1

[0][1][2]      +     [5]{#5}{#5}          ================>       [5][6][7]
          

EX = 2

    3 X 3                    1 X 3
                        # this array repeating 
[1]   [1]  [1]          [0]   [1]    [2]                              [1] [2] [3]
[1]   [1]  [1]   +      {#0}  {#1}  {#2}      ================>       [1] [2] [3]
[1]   [1]  [1]          {#0}  {#1}  {#2}                              [1] [2] [3]

EX = 3

      3 X 1                   1 X 3 

[0]   {#0}  {#0}        [0]   [1]    [2]                              [0] [1] [2]
[1]   {#1}  {#1}   +    {#0}  {#1}  {#2}   ================>          [1] [2] [3]
[2]   {#2}  {#2}        {#0}  {#1}  {#2}                              [2] [3] [4]

'''


#RULES
# 1️⃣ Step 1: Shapes ko Right Se Left Compare Karo

# 👉 Example:
# 	•	A.shape = (2, 3)
# 	•	B.shape = (3,)

# Yaha hum right se dimension check karenge:
# 	•	A: (2, 3)
# 	•	B:    (3,)

# → 3 and 3 → Match ✅
# → 2 and (nothing) → (Nothing is considered as 1) → So, 2 and 1 → OK ✅

# 👉 So broadcasting kaam karega.
# Result shape → (2, 3)


# 2️⃣ Step 2: Dimension Match or 1 Allowed

# 👉 Rules per dimension:
# 	•	If dimension A == dimension B → OK
# 	•	If one of them is 1 → OK
# 	•	Else → ❌ Error



# 🔔 Broadcasting Rule:

# If two array dimensions are compatible when:
# 	•	They are equal, or
# 	•	One of them is 1

# Otherwise → Error


# lets take an example....... let (4,3) and (3) are 2 arrays we know that (4,3) was 2d and (3) was 1d array so first we will convert 1d into 2d (3)-----> (1,3) is converted.... now i have to stretch the (1,3) to (4,3)which cause it to run 

# (2,2) and (4,4) ye nhi hoga bcz yaha strectch krne ke liye 1 nhi hai ## jab tak srtrech krne ke liye 1 na toh tab tak ye nhi hota stretch ... 


