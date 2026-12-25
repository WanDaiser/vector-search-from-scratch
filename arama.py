import numpy as np 

def benzerlik(a,b):
    a = np.array(a)
    b = np.array(b)
    a_len=np.linalg.norm(a)
    b_len=np.linalg.norm(b)
    if a_len == 0 or b_len == 0:
        return 0.0
    return a @ b / (a_len * b_len)
