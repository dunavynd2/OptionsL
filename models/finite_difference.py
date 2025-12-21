import numpy as np

def crank_nicolson_bs(spot, strike, rate, vol, T, Smax=200, M=100, N=100):
    # Grid setup
    dt = T/N
    dS = Smax/M
    S = np.linspace(0, Smax, M+1)
    V = np.maximum(S-strike, 0)  # Payoff at expiry
    
    # Coefficients
    alpha = 0.25*dt*(vol**2*(np.arange(M+1))**2 - rate*np.arange(M+1))
    beta = -dt*0.5*(vol**2*(np.arange(M+1))**2 + rate)
    gamma = 0.25*dt*(vol**2*(np.arange(M+1))**2 + rate*np.arange(M+1))
    
    # Tridiagonal matrices
    A = np.zeros((M-1, M-1))
    B = np.zeros((M-1, M-1))
    
    for i in range(M-1):
        if i > 0:
            A[i,i-1] = -alpha[i+1]
            B[i,i-1] = alpha[i+1]
        A[i,i] = 1 - beta[i+1]
        B[i,i] = 1 + beta[i+1]
        if i < M-2:
            A[i,i+1] = -gamma[i+1]
            B[i,i+1] = gamma[i+1]
    
    # Time stepping
    for n in range(N):
        V_inner = V[1:-1]
        rhs = B @ V_inner
        V_new = np.linalg.solve(A, rhs)
        V[1:-1] = V_new
    
    # Interpolate for spot
    return np.interp(spot, S, V)
