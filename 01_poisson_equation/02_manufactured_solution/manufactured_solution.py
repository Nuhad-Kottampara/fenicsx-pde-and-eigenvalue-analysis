"""
Manufactured-solution verification for the two-dimensional Poisson equation.

Exact solution:
    u_exact(x, y) = sin(pi*x)*sin(pi*y)

The problem is solved on progressively refined triangular meshes.
"""

from mpi4py import MPI
from dolfinx import mesh, fem
from dolfinx.fem.petsc import LinearProblem

import ufl
import numpy as np


# Mesh resolutions for the convergence study
N_values = [8, 16, 32, 64]

# Store results from each mesh
results = []

for N in N_values:

    # Create the computational domain
    domain = mesh.create_unit_square(
        MPI.COMM_WORLD,
        N,
        N,
        cell_type=mesh.CellType.triangle
    )

    # Define the finite-element function space
    V = fem.functionspace(domain, ("Lagrange", 1))

    # Define spatial coordinates and the exact solution
    x = ufl.SpatialCoordinate(domain)
    u_exact = ufl.sin(ufl.pi * x[0]) * ufl.sin(ufl.pi * x[1])

    # Source term obtained from -Laplacian(u_exact)
    f = 2.0 * ufl.pi**2 * ufl.sin(ufl.pi * x[0]) * ufl.sin(ufl.pi * x[1])

    # Identify the four boundaries of the unit square
    def boundary(x):
        return (
            np.isclose(x[0], 0.0)
            | np.isclose(x[0], 1.0)
            | np.isclose(x[1], 0.0)
            | np.isclose(x[1], 1.0)
        )

    # Locate boundary degrees of freedom
    boundary_dofs = fem.locate_dofs_geometrical(V, boundary)

    # Apply homogeneous Dirichlet boundary conditions
    u_D = fem.Function(V)
    u_D.x.array[:] = 0.0
    bc = fem.dirichletbc(u_D, boundary_dofs)

    # Define trial and test functions
    u = ufl.TrialFunction(V)
    v = ufl.TestFunction(V)

    # Weak variational formulation
    a = ufl.inner(ufl.grad(u), ufl.grad(v)) * ufl.dx
    L = f * v * ufl.dx

    # Configure and solve the linear system
    problem = LinearProblem(
        a,
        L,
        bcs=[bc],
        petsc_options_prefix=f"manufactured_poisson_{N}_",
        petsc_options={
            "ksp_type": "preonly",
            "pc_type": "lu"
        }
    )

    uh = problem.solve()

    # Assemble squared L2 error
    error_L2_form = fem.form(
        ufl.inner(uh - u_exact, uh - u_exact) * ufl.dx
    )

    # Assemble squared H1 seminorm error
    error_H1_form = fem.form(
        ufl.inner(
            ufl.grad(uh - u_exact),
            ufl.grad(uh - u_exact)
        ) * ufl.dx
    )

    # Sum local error contributions across MPI processes
    local_L2_squared = fem.assemble_scalar(error_L2_form)
    local_H1_squared = fem.assemble_scalar(error_H1_form)

    global_L2_squared = domain.comm.allreduce(local_L2_squared, op=MPI.SUM)
    global_H1_squared = domain.comm.allreduce(local_H1_squared, op=MPI.SUM)

    L2_error = np.sqrt(global_L2_squared)
    H1_seminorm_error = np.sqrt(global_H1_squared)

    results.append((N, L2_error, H1_seminorm_error))

    if domain.comm.rank == 0:
        print(f"Mesh resolution: {N} x {N}")
        print(f"L2 error: {L2_error:.6e}")
        print(f"H1 seminorm error: {H1_seminorm_error:.6e}")
        print("-" * 50)


# Print convergence rates on the root MPI process
if MPI.COMM_WORLD.rank == 0:
    print("\nMesh convergence results")
    print(
        f"{'N':>8} {'L2 error':>16} {'L2 rate':>12} "
        f"{'H1 seminorm':>16} {'H1 rate':>12}"
    )

    for i, (N, L2_error, H1_error) in enumerate(results):
        if i == 0:
            L2_rate_text = "-"
            H1_rate_text = "-"
        else:
            previous_N, previous_L2, previous_H1 = results[i - 1]
            refinement_ratio = N / previous_N

            L2_rate = np.log(previous_L2 / L2_error) / np.log(refinement_ratio)
            H1_rate = np.log(previous_H1 / H1_error) / np.log(refinement_ratio)

            L2_rate_text = f"{L2_rate:.3f}"
            H1_rate_text = f"{H1_rate:.3f}"

        print(
            f"{N:8d} {L2_error:16.6e} {L2_rate_text:>12} "
            f"{H1_error:16.6e} {H1_rate_text:>12}"
        )
