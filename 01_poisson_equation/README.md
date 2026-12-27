# 01 — Two-Dimensional Poisson Equation

## 1. Problem Definition

The first numerical implementation solves the two-dimensional Poisson equation over a unit square domain.

The governing equation is:

$$
-\nabla^2 u = f \quad \text{in } \Omega
$$

where the computational domain and source term are:

$$
\Omega = [0,1]\times[0,1]
$$

$$
f=1
$$

Homogeneous Dirichlet boundary conditions are prescribed on all four boundaries:

$$
u=0 \quad \text{on } \partial\Omega
$$

## 2. Numerical Formulation

The strong form is transformed into a weak (variational) formulation using integration by parts.

The objective is to find a function belonging to the following Sobolev space:

$$
u \in H_0^1(\Omega)
$$

such that:

$$
\int_\Omega \nabla u \cdot \nabla v \, d\Omega
=
\int_\Omega f v \, d\Omega
$$

for every admissible test function:

$$
v \in H_0^1(\Omega)
$$

Here, the Sobolev space is:

$$
H_0^1(\Omega)
$$

It consists of functions with square-integrable first derivatives and zero values on the boundary.

This variational formulation is the starting point for the finite element discretisation.

## 3. Finite Element Discretisation

The computational domain is discretised using a triangular mesh.

| Parameter | Configuration |
|---|---|
| Domain | Unit square |
| Mesh divisions | 32 × 32 |
| Element type | Triangle |
| Finite element family | Lagrange |
| Polynomial degree | 1 |
| Boundary conditions | Homogeneous Dirichlet |
| Linear solver | PETSc LU |

The unknown solution is approximated using first-order Lagrange basis functions.

## 4. Implementation

The numerical problem is implemented in Python using:

- **DOLFINx:** Mesh generation and finite element operations.
- **UFL:** Definition of the variational formulation.
- **PETSc:** Assembly and solution of the linear system.
- **NumPy:** Numerical solution statistics.
- **ParaView:** Post-processing and visualisation.

## 5. Numerical Results

The computed solution has the following characteristics:

- Minimum value: approximately 0.000000
- Maximum value: approximately 0.073615
- Zero solution along all four boundaries.
- Symmetric interior solution with a maximum near the domain centre.

### Solution Visualisation

![Two-dimensional Poisson equation solution](results/poisson_solution.png)

## 6. Project Files

| File | Description |
|---|---|
| `poisson.py` | FEniCSx implementation |
| `results/poisson_solution.xdmf` | Mesh and solution metadata |
| `results/poisson_solution.h5` | Numerical solution data |
| `results/poisson_solution.png` | ParaView visualisation |

## 7. Further Work

The following investigations will extend this implementation:

1. Derivation and verification of the analytical solution.
2. Mesh refinement and numerical convergence studies.
3. Evaluation of discretisation errors.
4. Comparison of different finite element orders.
5. Extension to other partial differential equations.
6. Introduction to numerical eigenvalue problems.