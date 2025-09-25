# same as cumsum but here we do product of numbers like addition in sumsum


import numpy as np

a = np.random.randint(1,100,15)   # 1d

print(a)


a1 = np.cumprod(a)
print(a1)


# output

# [52 30 42 19 82  7 28 90 74 65  7 83 52 97  6]
# [                 52                1560               65520
#              1244880           102080160           714561120
#          20007711360       1800694022400     133251357657600
#     8661338247744000   60629367734208000 5032237521939264000
#  3421934108908005376 -113784762695407616 -682708576172445696]