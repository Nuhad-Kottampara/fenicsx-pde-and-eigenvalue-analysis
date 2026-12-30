# FEniCSx — PDE and Eigenvalue Analysis

**Numerical implementation of finite element methods using Python and FEniCSx.**

## Overview

This repository documents an independent exploration of the Finite Element Method (FEM) through the implementation and numerical investigation of partial differential equations (PDEs).

The focus is on understanding the mathematical foundations of FEM and translating variational formulations into computational implementations using FEniCSx.

The long-term objective is to develop practical experience in numerical PDE solving, discretisation methods, convergence analysis and eigenvalue problems.

## Objectives

- Understand the mathematical foundations of FEM.
- Derive and implement weak formulations of PDEs.
- Develop numerical solvers using FEniCSx and DOLFINx.
- Investigate mesh refinement and numerical convergence.
- Evaluate numerical accuracy and solver performance.
- Explore linear and nonlinear eigenvalue problems.

## Investigations

| No. | Investigation | Status |
|---|---|---|
| 01 | Two-dimensional Poisson equation |Completed |
| 02 | Heat equation | Planned |
| 03 | Mesh refinement and convergence | Planned |
| 04 | Convection–diffusion equation | Planned |
| 05 | Linear eigenvalue problems | Planned |
| 06 | Nonlinear eigenvalue problems | Planned |

## 01 — Two-Dimensional Poisson Equation

Implementation and numerical investigation of the 2D Poisson equation using FEniCSx and first-order Lagrange (P1) triangular elements.

The investigation covers:

- Finite element formulation and implementation.
- Manufactured solution verification.
- L² and H¹ error analysis.
- Mesh refinement and convergence assessment.

[Explore the Poisson investigation](01_poisson_equation/README.md)

## Technology Stack

| Technology | Application |
|---|---|
| Python | Numerical implementation |
| FEniCSx / DOLFINx | Finite element computations |
| UFL | Variational formulation |
| Basix | Finite element definitions |
| PETSc | Numerical linear algebra |
| NumPy | Numerical data processing |
| ParaView | Scientific visualisation |
| Linux / WSL | Development environment |
| Git | Version control |

## Repository Structure

```text
fenicsx-pde-and-eigenvalue-analysis/
│
├── 01_poisson_equation/
│   ├── README.md
│   │
│   ├── 01_initial_implementation/
│   │   ├── README.md
│   │   ├── poisson.py
│   │   └── results/
│   │
│   └── 02_manufactured_solution/
│       ├── README.md
│       ├── manufactured_solution.py
│       ├── plot_convergence.py
│       └── results/
│
├── README.md
└── .gitignore
```

The repository will expand as additional numerical investigations are implemented.

## Research Direction

A particular area of interest is the numerical investigation of eigenvalue problems arising in fluid mechanics.

Future investigations will focus on mathematical formulation, finite element discretisation, numerical solution techniques, convergence behaviour and parameter sensitivity.

## Project Scope

This is an independent technical learning and implementation project. It aims to develop a deeper understanding of finite element methods and numerical techniques for solving PDEs, with an eventual focus on computational fluid dynamics and scientific computing.

All implementations, numerical results and investigations will be documented as the project develops.