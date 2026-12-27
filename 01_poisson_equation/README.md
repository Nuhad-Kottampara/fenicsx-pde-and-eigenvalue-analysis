# 2D Poisson Equation Using FEniCSx

## 1. Problem Definition

This investigation implements a two-dimensional Poisson equation using the finite element method (FEM) and the FEniCSx framework.

The governing equation is:

```math
-\nabla^2 u = f \quad \text{in } \Omega
```

where:

- $u$ is the unknown scalar field.
- $f$ is the source term.
- $\Omega$ is the computational domain.

**Computational domain:** Two-dimensional unit square, $[0,1] \times [0,1]$.

**Source term:** $f = 1$.

**Boundary conditions:** Homogeneous Dirichlet conditions, $u = 0$, on all four boundaries.

## 2. Numerical Formulation

The strong form is transformed into a weak (variational) formulation using integration by parts.

The objective is to find a function $u$ belonging to the Sobolev space $H_0^1(\Omega)$, such that:

```math
\int_\Omega \nabla u \cdot \nabla v \, d\Omega
=
\int_\Omega f v \, d\Omega
```

for every admissible test function $v \in H_0^1(\Omega)$.

The space $H_0^1(\Omega)$ consists of functions with square-integrable first derivatives and zero boundary values, understood in the trace sense.

The weak formulation reduces the derivative requirement from second derivatives in the strong form to first derivatives, making the problem suitable for finite element discretisation.

## 3. Finite Element Discretisation

The computational domain is discretised using a triangular mesh.

The solution is approximated using first-order Lagrange (P1) finite elements.

The resulting discrete problem is expressed as a linear system:

```math
\mathbf{K}\mathbf{u} = \mathbf{F}
```

where:

- $\mathbf{K}$ is the assembled stiffness matrix.
- $\mathbf{u}$ is the vector of unknown nodal values.
- $\mathbf{F}$ is the assembled load vector.

## 4. Implementation

The implementation uses the following components:

| Component | Purpose |
|---|---|
| DOLFINx | Mesh generation, function spaces and finite element problem |
| UFL | Variational formulation |
| Basix | Finite element definitions |
| PETSc | Linear system solution |
| NumPy | Numerical data processing |
| ParaView | Solution visualisation |

### Numerical configuration

| Parameter | Value |
|---|---|
| Domain | 2D unit square |
| Mesh resolution | 32 × 32 |
| Element type | First-order Lagrange (P1) |
| Source term | 1 |
| Boundary condition | Homogeneous Dirichlet |
| Linear solver | PETSc with LU preconditioning |

## 5. Numerical Results

The implementation completed successfully.

| Quantity | Result |
|---|---:|
| Minimum solution value | 0.000000 |
| Maximum solution value | 0.073615 |

The computed solution exhibits a symmetric distribution, with zero values along the boundaries and a maximum near the centre of the domain.

### Solution Visualisation

![Numerical solution of the 2D Poisson equation](results/poisson_solution.png)

## 6. Project Files

```text
01_poisson_equation/
├── README.md
├── poisson.py
└── results/
    ├── poisson_solution.h5
    ├── poisson_solution.xdmf
    └── poisson_solution.png
```

## 7. Further Numerical Investigations

The following investigations are planned:

- Verification against a manufactured analytical solution.
- Mesh refinement and convergence analysis.
- Calculation of L2 and H1 error norms.
- Extension to convection-diffusion equations.
- Application of finite element methods to eigenvalue problems.

## 8. Learning Outcomes

This investigation provides practical experience with:

- Formulating a partial differential equation in weak form.
- Defining finite element function spaces.
- Applying Dirichlet boundary conditions.
- Assembling and solving a finite element linear system.
- Exporting numerical results for post-processing.
- Visualising finite element solutions using ParaView.