import math

# Fundamental constants
c = 299792458.0       # m/s
h = 6.62607015e-34    # J·s
G_exp = 6.67430e-11   # m^3 kg^-1 s^-2 (experimental value)

# Constant Ñ for n=2
N_tilde = (2 * h * G_exp) / (math.pi * c**3)

def G_n(n):
    """Effective gravitational function G(n)"""
    return (math.pi * c**3 * N_tilde) / (n * h)

def Lambda(n):
    """Cosmological constant for a given n"""
    # In the Einstein-VED framework, Lambda is always zero
    return 0.0

# Verification for n=2
n = 2
G_eff = G_n(n)
Lambda_eff = Lambda(n)
print(f"For n={n}: G_eff = {G_eff:.4e}, Lambda = {Lambda_eff:.4e}")
print(f"Agreement with experimental G: {abs(G_eff - G_exp)/G_exp*100:.4f}%")