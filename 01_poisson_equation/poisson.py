
"""
Two-dimensional Poisson equation using FEniCSx.

Domain: Unit square
Elements: Linear triangular Lagrange elements
Boundary conditions: Homogeneous Dirichlet
Linear solver: PETSc LU
"""

from mpi4py import MPI
from dolfinx import mesh, fem, io
from dolfinx.fem.petsc import LinearProblem

import ufl
import numpy as np


# Create the computational domain
domain = mesh.create_unit_square(
    MPI.COMM_WORLD,
    32,
    32,
    cell_type=mesh.CellType.triangle
)

# Define the finite element space
V = fem.functionspace(domain, ("Lagrange", 1))


# Identify the four boundaries of the domain
def boundary(x):
    return (
        np.isclose(x[0], 0.0)
        | np.isclose(x[0], 1.0)
        | np.isclose(x[1], 0.0)
        | np.isclose(x[1], 1.0)
    )


boundary_dofs = fem.locate_dofs_geometrical(V, boundary)

# Apply zero Dirichlet boundary conditions
u_D = fem.Function(V)
u_D.x.array[:] = 0.0

bc = fem.dirichletbc(u_D, boundary_dofs)


# Define the variational problem
u = ufl.TrialFunction(V)
v = ufl.TestFunction(V)

f = fem.Constant(domain, 1.0)

a = ufl.inner(ufl.grad(u), ufl.grad(v)) * ufl.dx
L = f * v * ufl.dx


# Solve the resulting linear system
problem = LinearProblem(
    a,
    L,
    bcs=[bc],
    petsc_options_prefix="poisson_",
    petsc_options={
        "ksp_type": "preonly",
        "pc_type": "lu"
    }
)

uh = problem.solve()


# Report solution statistics
values = uh.x.array

print("Poisson problem completed")
print(f"Minimum: {np.min(values):.6f}")
print(f"Maximum: {np.max(values):.6f}")


# Export the numerical solution for ParaView
with io.XDMFFile(
    domain.comm,
    "results/poisson_solution.xdmf",
    "w"
) as file:
    file.write_mesh(domain)
    file.write_function(uh)

print("Solution exported successfully.")
