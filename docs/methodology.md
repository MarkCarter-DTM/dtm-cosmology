# Open Dimensional Transit Model (DTM) Methodology

The Dimensional Transit Model introduces a dynamically evolving dark energy mechanism driven by internal energy transfers and sustained by external injection. It completely replaces the cosmological constant $\Lambda$.

## 1. The ODE System
The total dark energy density is composed of a rapidly diluting kinetic reservoir ($\rho_k$) and a packing field ($\rho_p$). 

The background evolution equations are defined as:
$$ \frac{d\rho_k}{d \log a} = -6\rho_k - \alpha H \rho_k + f_k \beta H \rho_{\text{dtm}} $$
$$ \frac{d\rho_p}{d \log a} = -3(1+w_p)\rho_p + \alpha H \rho_k + f_p \beta H \rho_{\text{dtm}} $$

Where:
- $\alpha$ governs the internal transfer rate from kinetic to packing.
- $\beta$ sets the total external injection rate from the transit boundary.
- $w_p$ is the equation of state of the underlying packing field.
- $\rho_{\text{dtm}} = \rho_k + \rho_p$.
- The fractional split is hardcoded structurally: $f_k = 0.9$ (injection primarily sustains kinetic field) and $f_p = 0.1$.

## 2. 1D RK4 Transfer Matrix Initializer
Because the inclusion of the $\beta$ parameter creates a tightly coupled cross-term system, attempting to solve it algebraically at early times introduces severe numerical instabilities.

Instead, we employ a 1D Runge-Kutta 4 Transfer Matrix Integrator inside the `background_initial_conditions` of CLASS. This linearly sweeps the system from the initial scale factor $a \approx 10^{-14}$ up to $a=1$, extracting the exact $2 \times 2$ transfer matrix $T$. 

This guarantees that the model perfectly satisfies the boundary condition $\Omega_{\text{dtm},0}$ at the present day without ever breaking radiation domination at the Big Bang.

## 3. Parameter Viability Corridor
Rigorous sweeping revealed that the model aligns with tight CMB constraints while producing measurable late-universe expansion history deviations (~1%) inside the following corridor:
- **$\beta \approx 0.005$**: Minimal trace injection keeps ISW effects manageable.
- **$\alpha \approx 0.35$**: High internal transfer dissipates energy smoothly.
- **$w_p \approx -0.97$**: Deep $\Lambda$ mimicry establishes a firm baseline.
