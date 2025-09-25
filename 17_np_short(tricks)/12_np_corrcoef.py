# corrcof = colreation cofficient 

'''✅ Correlation Coefficient – Simple Definition

👉 Correlation Coefficient ek number hota hai jo batata hai ki do variables (data sets) ka relationship kaisa hai.
	•	Agar dono variables ek sath bade ya chhote ho rahe hain → Positive Correlation
	•	Agar ek variable bada ho raha hai aur doosra chhota ho raha hai → Negative Correlation
	•	Agar koi clear relation nahi → No Correlation
    
    
⸻

✅ Easy Analogy
	•	📈 Stock Price of Company A and Company B both going up → Positive correlation
	•	📉 Rainfall and number of sunbathers → Negative correlation
	•	🎲 Random numbers → No correlation (close to 0)
    
    

maan lo do number ahi x and y toh corelation in do number ke beeh ami relation batayega agr x = salary hai aur y = experince hai aur value coraltion ki 0 hai toh mtlb :::

if value of corelation isw 0 then it means due to increase or decrease of salary was not depent on each other salary aur experinece ke bich mai koi realtion nhi hoga


if corelation is one (1) then it means that the experince and salary are co-related to each other jitne amount se experinec ebadega utne amount se salary badegi 


if corelation is (-1) than it means negative co-relation in ehich agr salary badi toh experince kum hoga typee....
    '''


import numpy as np 
# let take an example
salary = np.array([200000,40000,60000,25000,35000,60000])
experince = np.array([1,2,3,4,5,6])


a = np.corrcoef(salary,experince)
print(a)

# output
# [[ 1.         -0.61494005]
#  [-0.61494005  1.        ]]

