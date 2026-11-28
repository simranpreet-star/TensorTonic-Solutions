from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    a=np.asarray(x,dtype=float)
    mean=np.mean(a)
    median=np.median(a)
    freq=Counter(x)
    mode=freq.most_common(1)[0][0]
    output={}
    output["mean"]=mean
    output["median"]=median
    output["mode"]=mode
    return output
    pass