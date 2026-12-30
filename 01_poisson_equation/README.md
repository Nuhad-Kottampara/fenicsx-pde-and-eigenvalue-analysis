# 2D Poisson Equation Using FEniCSx

## Overview

This directory contains a numerical investigation of the two-dimensional Poisson equation using the Finite Element Method (FEM) and the FEniCSx framework.

The objective is to develop a practical understanding of finite element discretisation, variational formulations, numerical solution techniques, solution verification and mesh convergence.

The investigation is organised into individual studies, each addressing a specific aspect of solving and analysing the Poisson equation.

## Governing Equation

The general form of the Poisson equation considered in this investigation is:

```math
-\nabla^2 u = f \quad \text{in } \Omega
```

where:

- $u$ is the unknown scalar field.
- $f$ is the source term.
- $\Omega$ is the computational domain.

The computational domain is a two-dimensional unit square:

```math
\Omega = [0,1] \times [0,1]
```

Homogeneous Dirichlet boundary conditions are considered:

```math
u = 0 \quad \text{on } \partial\Omega
```

The specific source terms and analytical solutions depend on the individual numerical study.

## Numerical Methodology

The Poisson equation is formulated and solved using the finite element method.

The general numerical workflow consists of:

1. Defining the computational domain and mesh.
2. Constructing the finite element function space.
3. Applying the prescribed boundary conditions.
4. Deriving the weak variational formulation.
5. Assembling the discrete finite element system.
6. Solving the resulting linear system.
7. Evaluating numerical accuracy and convergence.
8. Exporting and visualising computational results.

First-order Lagrange (P1) triangular elements are used in the initial implementation.

## Software and Technologies

| Component | Purpose |
|---|---|
| Python | Numerical implementation |
| FEniCSx / DOLFINx | Finite element framework |
| UFL | Variational formulation |
| Basix | Finite element definitions |
| PETSc | Linear algebra and solver operations |
| NumPy | Numerical data processing |
| Matplotlib | Numerical plotting and convergence visualisation |
| ParaView | Visualisation of finite element solutions |
| Git / GitHub | Version control and project documentation |

## Investigation Structure

The numerical investigation is organised into separate directories:

```text
01_poisson_equation/
│
├── README.md
│
├── 01_initial_implementation/
│   ├── README.md
│   ├── poisson.py
│   └── results/
│       ├── poisson_solution.h5
│       ├── poisson_solution.xdmf
│       └── poisson_solution.png
│
└── 02_manufactured_solution/
    ├── README.md
    ├── manufactured_solution.py
    ├── plot_convergence.py
    └── results/
        ├── l2_convergence.png
        └── h1_seminorm_convergence.png
```

Each study contains its own implementation, documentation and relevant numerical results.

## Numerical Verification and Analysis

Numerical verification is an important part of this investigation.

Where an analytical solution is available, the numerical solution can be compared against it to quantify discretisation errors.

The following error measures are relevant:

- **L² error:** Measures the difference between the numerical and analytical solution.
- **H¹ seminorm error:** Measures the difference between their spatial gradients.

Mesh refinement is used to investigate how numerical errors change as the characteristic mesh size decreases.

For sufficiently smooth solutions and suitable meshes, first-order Lagrange finite elements are expected to exhibit second-order convergence in the L² norm and first-order convergence in the H¹ seminorm.

## Scope

This investigation provides a foundation for understanding finite element methods and their application to partial differential equations.

The numerical methods, implementation techniques and verification procedures developed here provide a basis for subsequent investigations involving more complex PDEs, coupled physical phenomena and eigenvalue problems.