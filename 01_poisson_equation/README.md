# 01 — Two-Dimensional Poisson Equation

## 1. Problem Definition

The first numerical implementation solves the two-dimensional Poisson equation over a unit square domain.

The governing equation is:

$$
-\nabla^2 u = f \quad \text{in } \Omega
$$

The computational domain is:

$$
\Omega = [0,1]\times[0,1]
$$

The source term is constant:

$$
f=1
$$

Homogeneous Dirichlet boundary conditions are prescribed on all four boundaries:

$$
u=0 \quad \text{on } \partial\Omega
$$

The objective is to obtain the numerical solution over the computational domain using the Finite Element Method.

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

It consists of functions with square-integrable first derivatives and zero values on the boundary, understood in the trace sense.

The weak formulation reduces the derivative requirement from the second derivatives in the strong form to first derivatives, making the problem suitable for standard first-order finite element discretisation.

## 3. Finite Element Discretisation

The computational domain is discretised using a triangular mesh.

The approximate solution is represented using first-order Lagrange basis functions.

The finite element approximation is:

$$
u_h = \sum_{i=1}^{N} U_i \phi_i
$$

where:

- $U_i$ represents the unknown nodal coefficients.
- $\phi_i$ represents the finite element basis functions.
- $N$ represents the total number of degrees of freedom.

The resulting variational problem produces a linear algebraic system:

$$
\mathbf{K}\mathbf{U}=\mathbf{b}
$$

where:

- $\mathbf{K}$ is the assembled stiffness matrix.
- $\mathbf{U}$ is the vector of unknown nodal coefficients.
- $\mathbf{b}$ is the assembled load vector.

The stiffness matrix and load vector are assembled from the discrete weak formulation.

### Numerical Configuration

| Parameter | Configuration |
|---|---|
| Domain | Unit square |
| Mesh divisions | 32 × 32 |
| Element type | Triangle |
| Finite element family | Lagrange |
| Polynomial degree | 1 |
| Boundary conditions | Homogeneous Dirichlet |
| Linear solver | PETSc LU |
## 4. Implementation

The numerical problem is implemented in Python using FEniCSx.

| Component | Application |
|---|---|
| DOLFINx | Mesh generation and finite element operations |
| UFL | Definition of the variational formulation |
| Basix | Finite element definitions |
| PETSc | Linear algebra and system solution |
| NumPy | Numerical data processing |
| ParaView | Scientific visualisation |

The implementation includes:

1. Computational domain and mesh generation.
2. Finite element function-space definition.
3. Boundary identification and Dirichlet condition application.
4. Construction of trial and test functions.
5. Definition of the variational bilinear and linear forms.
6. Assembly and solution of the linear system.
7. Export of the numerical solution in XDMF format.

## 5. Numerical Results

The initial simulation completed successfully.

### Computed Solution Statistics

| Quantity | Value |
|---|---:|
| Minimum solution value | 0.000000 |
| Maximum solution value | 0.073615 |

The computed solution exhibits:

- Zero values along all four boundaries.
- A positive solution throughout the interior.
- A maximum near the centre of the domain.
- Symmetry about both centre axes.

### Solution Visualisation

![Two-dimensional Poisson equation solution](results/poisson_solution.png)

The observed solution is consistent with the positive source term and homogeneous Dirichlet boundary conditions.

## 6. Project Files

| File | Description |
|---|---|
| `poisson.py` | FEniCSx implementation |
| `results/poisson_solution.xdmf` | Mesh and solution metadata |
| `results/poisson_solution.h5` | Numerical solution data |
| `results/poisson_solution.png` | ParaView visualisation |

## 7. Further Numerical Investigations

The initial implementation establishes the basic FEM workflow. The following investigations are planned to evaluate its numerical accuracy and extend the implementation.

1. Derivation of an analytical or reference solution.
2. Mesh refinement and convergence analysis.
3. Evaluation of discretisation errors.
4. Comparison of different finite element orders.
5. Investigation of alternative numerical linear solvers.
6. Extension to additional partial differential equations.

## 8. Learning Outcomes

This implementation provides practical experience with:

- Mathematical formulation of an elliptic PDE.
- Transformation from strong to weak formulation.
- Trial and test functions.
- Finite element spaces and basis functions.
- Dirichlet boundary conditions.
- Numerical solution of an assembled linear system.
- Scientific post-processing and visualisation.

---

**Status:** Initial implementation completed. Quantitative verification and mesh convergence analysis remain to be investigated.