# Initial Implementation — 2D Poisson Equation Using FEniCSx

## 1. Overview

This study presents the initial implementation of the two-dimensional Poisson equation using the Finite Element Method (FEM) and the FEniCSx framework.

The objective is to establish a working finite element solver and understand the numerical workflow involved in solving an elliptic partial differential equation.

The implementation covers mesh generation, finite element space definition, boundary condition application, variational formulation, linear system solution and numerical result visualisation.

## 2. Problem Definition

The governing equation is:

```math
-\nabla^2 u = f \quad \text{in } \Omega
```

The computational domain is a two-dimensional unit square:

```math
\Omega = [0,1] \times [0,1]
```

**Problem configuration:**

| Parameter | Value |
|---|---|
| Domain | 2D unit square |
| Source term | $f=1$ |
| Boundary conditions | Homogeneous Dirichlet |
| Boundary value | $u=0$ |
| Mesh | Triangular |
| Mesh resolution | 32 × 32 |

## 3. Weak Variational Formulation

The strong form is transformed into a weak formulation using integration by parts.

The objective is to find a function $u$ belonging to the Sobolev space $H_0^1(\Omega)$, such that:

```math
\int_\Omega \nabla u \cdot \nabla v \, d\Omega
=
\int_\Omega f v \, d\Omega
```

for every admissible test function $v \in H_0^1(\Omega)$.

The homogeneous Dirichlet boundary conditions are incorporated into the finite element problem.

## 4. Finite Element Discretisation

The computational domain is discretised using triangular elements.

The solution is approximated using first-order Lagrange (P1) finite elements.

The resulting discrete system is expressed as:

```math
\mathbf{K}\mathbf{u} = \mathbf{F}
```

where:

- $\mathbf{K}$ is the assembled stiffness matrix.
- $\mathbf{u}$ is the vector of unknown nodal values.
- $\mathbf{F}$ is the assembled load vector.

## 5. Implementation

The numerical implementation is contained in `poisson.py`.

The main computational stages are:

1. Generate a two-dimensional triangular mesh.
2. Define the P1 Lagrange finite element function space.
3. Identify boundary degrees of freedom.
4. Apply homogeneous Dirichlet boundary conditions.
5. Define trial and test functions.
6. Construct the weak variational formulation.
7. Solve the resulting linear system using PETSc.
8. Export the numerical solution in XDMF format.

### Software Components

| Component | Purpose |
|---|---|
| DOLFINx | Mesh generation and finite element implementation |
| UFL | Variational formulation |
| Basix | Finite element definitions |
| PETSc | Linear system solution |
| NumPy | Numerical data processing |
| ParaView | Solution visualisation |

## 6. Numerical Results

The implementation completed successfully.

The computed solution statistics are:

| Quantity | Result |
|---|---:|
| Minimum solution value | 0.000000 |
| Maximum solution value | 0.073615 |

The numerical solution exhibits a symmetric spatial distribution, with zero values along the boundaries and a maximum near the centre of the computational domain.

### Solution Visualisation

![Numerical solution of the 2D Poisson equation](results/poisson_solution.png)

## 7. Output Files

The numerical solution is exported for post-processing and visualisation.

```text
01_initial_implementation/
│
├── README.md
├── poisson.py
│
└── results/
    ├── poisson_solution.h5
    ├── poisson_solution.xdmf
    └── poisson_solution.png
```

- `poisson.py`: Finite element solver implementation.
- `poisson_solution.h5`: Numerical solution data.
- `poisson_solution.xdmf`: Mesh and solution metadata for visualisation.
- `poisson_solution.png`: Visual representation of the computed solution.

## 8. Conclusion

The initial implementation successfully establishes a working FEniCSx solver for the two-dimensional Poisson equation.

It provides practical experience with finite element discretisation, weak variational formulations, boundary conditions and numerical linear system solution.

This implementation serves as the computational foundation for subsequent numerical verification and error analysis within the Poisson equation investigation.