"""
Plot mesh convergence for the manufactured Poisson problem.
"""

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


# Mesh resolutions
N = np.array([8, 16, 32, 64], dtype=float)

# Mesh size
h = 1.0 / N

# Measured numerical errors
L2_error = np.array([
    2.113277e-02,
    5.377435e-03,
    1.350436e-03,
    3.379923e-04
])

H1_error = np.array([
    4.317983e-01,
    2.175363e-01,
    1.089754e-01,
    5.451370e-02
])


# Calculate observed convergence rates
L2_rates = np.log(L2_error[:-1] / L2_error[1:]) / np.log(2)

H1_rates = np.log(H1_error[:-1] / H1_error[1:]) / np.log(2)


# Create results directory
results_dir = Path("results")
results_dir.mkdir(exist_ok=True)


# --------------------------------
# L2 convergence plot
# --------------------------------

plt.figure()

plt.loglog(h, L2_error, "o-", label="Measured L2 error")

reference_L2 = L2_error[0] * (h / h[0])**2

plt.loglog(h, reference_L2, "--", label="Reference slope: 2")

plt.xlabel("Mesh size (h = 1/N)")
plt.ylabel("L2 error")
plt.title("L2 Error Convergence")

plt.grid(True, which="both")
plt.legend()

plt.tight_layout()
plt.savefig(results_dir / "l2_convergence.png", dpi=300)
plt.show()


# --------------------------------
# H1 seminorm convergence plot
# --------------------------------

plt.figure()

plt.loglog(h, H1_error, "o-", label="Measured H1 seminorm error")

reference_H1 = H1_error[0] * (h / h[0])

plt.loglog(h, reference_H1, "--", label="Reference slope: 1")

plt.xlabel("Mesh size (h = 1/N)")
plt.ylabel("H1 seminorm error")
plt.title("H1 Seminorm Error Convergence")

plt.grid(True, which="both")
plt.legend()

plt.tight_layout()
plt.savefig(results_dir / "h1_seminorm_convergence.png", dpi=300)
plt.show()


# --------------------------------
# Print convergence rates
# --------------------------------

print("\nObserved convergence rates")

for i in range(len(L2_rates)):
    print(
        f"{int(N[i])} -> {int(N[i+1])}: "
        f"L2 = {L2_rates[i]:.3f}, "
        f"H1 = {H1_rates[i]:.3f}"
    )