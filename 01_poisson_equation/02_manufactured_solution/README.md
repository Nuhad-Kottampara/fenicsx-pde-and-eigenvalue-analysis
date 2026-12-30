# Manufactured Solution Verification — 2D Poisson Equation

## 1. Overview

This investigation verifies the numerical implementation of the two-dimensional Poisson equation using the Method of Manufactured Solutions (MMS).

Unlike the initial implementation, where the source term is constant, this study uses a specifically constructed analytical solution. The corresponding source term is derived analytically, allowing the numerical solution to be compared against a known exact solution.

The objectives are to:

- Verify the accuracy of the finite element implementation.
- Calculate numerical errors using the L² norm and H¹ seminorm.
- Investigate the effect of mesh refinement on numerical accuracy.
- Evaluate the observed orders of convergence for P1 finite elements.

## 2. Mathematical Formulation

The governing Poisson equation is:

```math
-\nabla^2 u = f \quad \text{in } \Omega
```

The computational domain is the two-dimensional unit square:

```math
\Omega = [0,1] \times [0,1]
```

Homogeneous Dirichlet boundary conditions are applied:

```math
u = 0 \quad \text{on } \partial\Omega
```

### 2.1 Manufactured Analytical Solution

The analytical solution is defined as:

```math
u_{\mathrm{exact}}(x,y) = \sin(\pi x)\sin(\pi y)
```

This function satisfies the prescribed homogeneous Dirichlet boundary conditions.

The corresponding source term is obtained by substituting the analytical solution into the governing equation:

```math
f = -\nabla^2 u_{\mathrm{exact}}
```

Taking the second derivatives with respect to the spatial coordinates gives:

```math
\frac{\partial^2 u_{\mathrm{exact}}}{\partial x^2}
=
-\pi^2\sin(\pi x)\sin(\pi y)
```

```math
\frac{\partial^2 u_{\mathrm{exact}}}{\partial y^2}
=
-\pi^2\sin(\pi x)\sin(\pi y)
```

Therefore, the manufactured source term becomes:

```math
f(x,y) = 2\pi^2\sin(\pi x)\sin(\pi y)
```

This provides a Poisson problem with a known analytical solution against which the numerical approximation can be verified.

## 3. Numerical Implementation

The problem is implemented using FEniCSx and first-order Lagrange (P1) triangular finite elements.

The numerical workflow consists of:

1. Generating the computational mesh.
2. Defining the finite element function space.
3. Defining the analytical solution and corresponding source term.
4. Applying homogeneous Dirichlet boundary conditions.
5. Constructing the weak variational formulation.
6. Solving the resulting linear system using PETSc.
7. Calculating numerical errors against the analytical solution.

### Software Components

| Component | Purpose |
|---|---|
| DOLFINx | Finite element implementation |
| UFL | Mathematical and variational expressions |
| Basix | Finite element definitions |
| PETSc | Linear system solution |
| NumPy | Error calculations and numerical processing |
| Matplotlib | Convergence plots |

## 4. Error Analysis

The numerical solution is denoted by $u_h$, while the exact analytical solution is denoted by $u_{\mathrm{exact}}$.

The numerical error is:

```math
e = u_h - u_{\mathrm{exact}}
```

Two error measures are used to evaluate the numerical accuracy.

### 4.1 L² Error

The L² error measures the difference between the numerical and analytical solutions over the computational domain.

```math
\|e\|_{L^2(\Omega)}
=
\left(
\int_\Omega |u_h-u_{\mathrm{exact}}|^2\,d\Omega
\right)^{1/2}
```

### 4.2 H¹ Seminorm Error

The H¹ seminorm measures the difference between the spatial gradients of the numerical and analytical solutions.

```math
|e|_{H^1(\Omega)}
=
\left(
\int_\Omega
|\nabla u_h-\nabla u_{\mathrm{exact}}|^2
\,d\Omega
\right)^{1/2}
```

These measures provide complementary information about the accuracy of the numerical approximation and its spatial gradients.

## 5. Mesh Convergence Study

A mesh refinement study is performed to investigate how the numerical errors change as the mesh resolution increases.

Four triangular mesh resolutions are considered:

| Mesh resolution | Number of divisions per direction |
|---|---:|
| 8 × 8 | 8 |
| 16 × 16 | 16 |
| 32 × 32 | 32 |
| 64 × 64 | 64 |

The mesh size parameter is defined as:

```math
h = \frac{1}{N}
```

where $N$ represents the number of divisions along each coordinate direction.

### 5.1 Numerical Results

The calculated errors are:

| Mesh | L² Error | H¹ Seminorm Error |
|---|---:|---:|
| 8 × 8 | 2.113277e-02 | 4.317983e-01 |
| 16 × 16 | 5.377435e-03 | 2.175363e-01 |
| 32 × 32 | 1.350436e-03 | 1.089754e-01 |
| 64 × 64 | 3.379923e-04 | 5.451370e-02 |

### 5.2 Observed Orders of Convergence

The observed convergence order between successive mesh resolutions is calculated using:

```math
p =
\frac{\log(E_{\mathrm{coarse}}/E_{\mathrm{fine}})}
{\log(h_{\mathrm{coarse}}/h_{\mathrm{fine}})}
```

where $E$ represents the corresponding numerical error.

The calculated convergence rates are:

| Mesh refinement | L² Order | H¹ Seminorm Order |
|---|---:|---:|
| 8 → 16 | 1.974 | 0.989 |
| 16 → 32 | 1.993 | 0.997 |
| 32 → 64 | 1.998 | 0.999 |

For sufficiently smooth solutions and suitable meshes, P1 finite elements are expected to exhibit:

- Second-order convergence in the L² norm.
- First-order convergence in the H¹ seminorm.

The observed convergence rates approach these theoretical values as the mesh is refined.

## 6. Convergence Visualisation

### L² Error Convergence

The L² error decreases approximately quadratically with mesh refinement.

![L2 error convergence](results/l2_convergence.png)

### H¹ Seminorm Convergence

The H¹ seminorm error decreases approximately linearly with mesh refinement.

![H1 seminorm error convergence](results/h1_seminorm_convergence.png)

The measured convergence curves closely follow their respective theoretical reference slopes.

## 7. Project Files

```text
02_manufactured_solution/
│
├── README.md
├── manufactured_solution.py
├── plot_convergence.py
│
└── results/
    ├── l2_convergence.png
    └── h1_seminorm_convergence.png
```

- `manufactured_solution.py`: Implements the manufactured Poisson problem, solves it on multiple mesh resolutions and calculates numerical errors and convergence rates.
- `plot_convergence.py`: Generates the L² and H¹ seminorm convergence plots.
- `l2_convergence.png`: Visualises L² error convergence.
- `h1_seminorm_convergence.png`: Visualises H¹ seminorm error convergence.

## 8. Conclusion

The manufactured-solution study provides quantitative verification of the FEniCSx implementation of the two-dimensional Poisson equation.

The numerical results demonstrate the expected convergence behaviour of first-order Lagrange finite elements.

The observed convergence orders approach 2.0 for the L² error and 1.0 for the H¹ seminorm error as the mesh is refined.

This confirms that the numerical implementation behaves consistently with the theoretical convergence properties of the finite element method for this problem.

The investigation establishes a foundation for further numerical studies involving more complex partial differential equations and finite element formulations.