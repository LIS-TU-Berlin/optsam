---
hide-toc: true
firstpage:
lastpage:
---

```{toctree}
:hidden:
:caption: Tutorials
examples/nlp_interface
examples/test_problems
examples/compare_solvers
examples/NLP_sampling_example
examples
```

```{toctree}
:hidden:
:caption: Development

Github <https://github.com/LIS-TU-Berlin/optsam>
```

# OptSam - Optimization and Sampling Library

A package defining an NLP abstraction, including constrained sparse NLP solvers, NLP sampling, zero-order methods, and test problems. The core abstraction is a (constrained) nonlinear program of the form

$$
\min_{x \in \mathbb{R}^n} \sum_{j\in\texttt{F}} \phi_j(x) + \sum_{j\in\texttt{S}} \phi_j(x)^{\!\top} \phi_j(x) 
\quad\text{s.t.}\quad
	\underset{j\in\texttt{I}}{\forall}: \phi_j(x) \le 0,
	\underset{j\in\texttt{E}}{\forall}: \phi_j(x) = 0 ~.
$$
Note that $\phi: \mathbb{R}^n \to \mathbb{R}^d$ is a single feature function where some entries define scalar cost terms ($\texttt{F}$), some define least squares terms ($\texttt{S}$), some define inequalities ($\texttt{I}$), and some equalities ($\texttt{E}$).
The solver requires access to an `evaluate` function, that returns $\phi(x) \in \mathbb{R}^d$ and the Jacobian of $J(x) \in \mathbb{R}^{d\times n}$ (optionally sparse in triplet format).
That Jacobian also defines the Gauss-Newton Hessian approximation for the least squares terms.
Optionally, the user can provide an additional `getFHessian` method, which should return the Hessian of the sum of all $\texttt{F}$ terms.

## Installation:

      pip install optsam

You might also need to install basic Ubuntu packages (dependencies via the robotics problems):

      sudo apt install liblapack3 freeglut3-dev libglu1-mesa libxrandr2 libfreetype6 fonts-ubuntu python3 python3-pip
      #in latest Ubuntu also:
	  cd /usr/lib/x86_64-linux-gnu/ && sudo ln -s libglut.so.3.12 libglut.so.3

## Example:

To define an NLP in python, you need a class which in its constructor defines the problem signature: the `dimension`, the `types` (a list of length $d$ with the types (`f`, `sos`, `ineq`, `eq`) of all features), and the `bounds` (a matrix $B\in\mathbb{R}^{2\times n}$ that defines the lower bound $B[0]$ and upper bound $B[1]$). Second, the class needs an `evaluate` that returns $\phi(x)$ and $J(x)$ for a given $x$. That's the minimal.

Optionally, the class can also provide a `getInitializationSample()` method that returns random initializations, `getFHessian(x)` which returns the Hessian at $x$ (which is guaranteed to be called only after `evaluate(x)` with the same $x$), and a `report(verbose, msg)` method. See the tutorials for more details.

```{code-block} python

import optsam as op
import numpy as np
import matplotlib.pylab as plt

# Define a SumOfSqr over 3 dimensions
class SimpleSumOfSqr:
    def __init__(self):
        self.dimension = 3
        self.types = [op.OT.sos] * 3
        self.bounds = np.array([[-2,-2,-2],[2,2,2]])

    def evaluate(self, x):
        phi = x.copy()
        phi[0] = phi[0] - 1.
        J = np.eye(phi.size)
        return phi, J
    
    def getInitializationSample(self):
        return np.random.uniform(self.bounds[0], self.bounds[1])

nlp = SimpleSumOfSqr()

# Define a solver
solver = op.NLP_Solver()
solver.setPyProblem(nlp)
solver.setSolver(op.OptMethod.Newton)

# Run the solver
solver.solve()
solver.getTrace_best()
```
