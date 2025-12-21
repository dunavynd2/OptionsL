import numpy as np

def crank_nicolson_bs(spot, strike, rate, vol, T, Smax=200, M=100, N=100):
    # Grid setup
    dt = T/N
    dS = Smax/M
    S = np.linspace(0, Smax, M+1)
    V = np.maximum(S-strike, 0)  # Payoff at expiry
    
    # Coefficients for Crank-Nicolson scheme
    # Using proper spatial coordinates: S[i] for grid points
    # For interior points, coefficients depend on the stock price at that grid point
    alpha = np.zeros(M+1)
    beta = np.zeros(M+1)
    gamma = np.zeros(M+1)
    
    for i in range(1, M):
        Si = i * dS
        alpha[i] = 0.25*dt*(vol**2*Si**2/dS**2 - rate*Si/dS)
        beta[i] = -dt*0.5*(vol**2*Si**2/dS**2 + rate)
        gamma[i] = 0.25*dt*(vol**2*Si**2/dS**2 + rate*Si/dS)
    
    # Tridiagonal matrices
    A = np.zeros((M-1, M-1))
    B = np.zeros((M-1, M-1))
    
    for j in range(M-1):
        i_idx = j + 1  # Interior grid point index
        if j > 0:
            A[j,j-1] = -alpha[i_idx]
            B[j,j-1] = alpha[i_idx]
        A[j,j] = 1 - beta[i_idx]
        B[j,j] = 1 + beta[i_idx]
        if j < M-2:
            A[j,j+1] = -gamma[i_idx]
            B[j,j+1] = gamma[i_idx]
    
    # Time stepping
    for n in range(N):
        V_inner = V[1:-1]
        rhs = B @ V_inner
        V_new = np.linalg.solve(A, rhs)
        V[1:-1] = V_new
    
    # Interpolate for spot
    return np.interp(spot, S, V)
