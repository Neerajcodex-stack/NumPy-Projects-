# this was never or rarely used in data science entire journey but learn just for knowledge

import numpy as np
# lets take an exsmaple
a1  = np.arange(12).reshape(3,4)
a2  = np.arange(12,24).reshape(3,4)


a = np.sin(a1)
print(a)

# output
# [[ 0.          0.84147098  0.90929743  0.14112001]
#  [-0.7568025  -0.95892427 -0.2794155   0.6569866 ]
#  [ 0.98935825  0.41211849 -0.54402111 -0.99999021]]

# similary we can use sin cos tan cot tan any tigno function