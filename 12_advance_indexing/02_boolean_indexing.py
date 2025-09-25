# boolean was very important abhi tak hum index position se cheezo ko nikal rhe the pr agr koi khde ki given array se aise number nikal ke de jo even hai ya jo 5 se divisible hai like thisss etc..... at this time we use boolean

import numpy as np 

a = np.random.randint(1,100,24).reshape(6,4) #actaully due to someones doubt we are using this long code bcz this random.randit(...) was a commnad which give result which was different....alg alg number honge sab kisi bache ne doubt kiya tha ki use kr skte hai aisa kuch tab ye likha 
print(a)   

# acutally we do same which we read bollean like::::

a1 = a>50 #ye coammnd har jage jake puchega ek ek number ki aap kya 50 > se bde ho?
print(a1)

'''[[False False  True False] #####output
 [False  True  True  True]
 [False  True  True False]    =====================>> BOLLEAN ARRAY
 [ True  True  True False]
 [ True False  True  True]
 [False  True  True False]]'''   

# now we use this bollean array as a mask called bolelan mask in which i put same bolean array into the original array fir usse ye hoga jha jha true hoga wo bach jayngeb abki khtam ho jynge 😀😀😀😀😀

a1 = a[a > 50]
print(a1)    # [63 90 84 57 99 57 61 95 53] output   😀😀😀😀😀 😀😀😀😀😀 😀😀😀😀😀 😀😀😀😀😀 😀😀😀😀😀


'''

                        . . . . . 
                  .                 .
                .       filter (impose)                .   
              ^                            =
[[False False False  True]    -      [[19 23 10 99]                   false(19) false(23) false(10) false(99)
 [False False  True False]   -        [19 17 69 39]      = = == = >>>>    .
 [ True False False False]     -      [64 32  2 31]                         . continue........
 [ True  True  True False]      -     [55 86 69 21]                           . and the result was only true
 [ True  True  True  True]       -    [85 74 70 68]                              same ................... 
 
                                                                                 output:
                                                                     [51 87 61 87 54 64 78 81 56 53 55]        great than 50               '''


# find all the even numbers":::::::::::::::::::::>>>>>>>

a2 = a % 2 == 0
print(a2)                

'''[[ True  True  True  True]
 [ True  True  True  True] output
 [False  True False False]
 [ True False False False]
 [False False False  True]
 [ True False  True False]]'''


# now make it numerics 
a3 = a[ a % 2 == 0]
print(a3)      #[40 44 68 72 70 82 40 66 62 38 32 36  8] output


#==============================================================================================================
# if i want it to select only even number and also the number was greater than 50..........
                                    
a7 = a[(a > 50) & (a % 2 == 0)] 
print(a7)      #output [92 86 72 98 96 46 68  4 86 88 88]
                       # [92 86 72 98 96 68 86 88 88]

#==============================================================================================================
# find the number which are  not divisible by 7 
a8 = a [~(a % 7 == 0)] # meaning of this code was [ is used to make it divisible ] and then (~) was known as not operator and then % is used to do divide logo and 7 is what we want but in this command we use not opeartor ~ which means it give the reverse result which was find the number who are not divisible from 7 
print(a8)
        # [ 3 60  3  9  6 8 59 90 94 26 18 76 64 18 71 68 72 78 90  9  8] output 



a9  = a[a  * 3 == 3]  
print(a9)






        

         




        






         
         



          
