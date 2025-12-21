from joblib import Parallel, delayed

def parallel_mc(func, param_list, n_jobs=4):
    return Parallel(n_jobs=n_jobs)(delayed(func)(*params) for params in param_list)
