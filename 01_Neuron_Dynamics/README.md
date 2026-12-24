# Hodgkin–Huxley Neuron Model

## 1. Overview

This project implements the classical Hodgkin–Huxley (HH) model to investigate how electrical signals are generated in biological neurons.

Originally developed by Alan Hodgkin and Andrew Huxley in 1952, the model describes the electrical behaviour of the neuronal membrane through voltage-dependent sodium and potassium ion channels, together with a passive leak current.

The model is implemented in Python by solving a system of four coupled nonlinear ordinary differential equations (ODEs).

## 2. Objectives

- Understand the electrical behaviour of a biological neuron.
- Implement the Hodgkin–Huxley model using Python.
- Numerically solve the coupled nonlinear differential equations.
- Study action potential generation under external current stimulation.
- Investigate sodium and potassium channel gating dynamics.
- Analyse ionic currents and resting membrane potential.
- Understand numerical stability and removable singularities in voltage-dependent rate equations.

## 3. Mathematical Model

The membrane potential is governed by:

\[
C_m\frac{dV}{dt}
= I_{\mathrm{ext}}-I_{\mathrm{Na}}-I_{\mathrm{K}}-I_{\mathrm{L}}
\]

The three ionic currents are defined as follows.

### Sodium current

\[
I_{\mathrm{Na}}=g_{\mathrm{Na}}m^3h(V-E_{\mathrm{Na}})
\]

### Potassium current

\[
I_{\mathrm{K}}=g_{\mathrm{K}}n^4(V-E_{\mathrm{K}})
\]

### Leak current

\[
I_{\mathrm{L}}=g_{\mathrm{L}}(V-E_{\mathrm{L}})
\]

The gating variables describe the voltage-dependent behaviour of the ion channels:

\[
\frac{dx}{dt}=\alpha_x(V)(1-x)-\beta_x(V)x
\]

where \(x\) represents the gating variables \(m\), \(h\), and \(n\).

- **m:** Sodium activation.
- **h:** Sodium inactivation.
- **n:** Potassium activation.

## 4. Model Parameters

| Parameter | Value | Unit |
|---|---:|---|
| Membrane capacitance (\(C_m\)) | 1.0 | µF/cm² |
| Maximum sodium conductance (\(g_{Na}\)) | 120.0 | mS/cm² |
| Maximum potassium conductance (\(g_K\)) | 36.0 | mS/cm² |
| Leak conductance (\(g_L\)) | 0.3 | mS/cm² |
| Sodium reversal potential (\(E_{Na}\)) | +50.0 | mV |
| Potassium reversal potential (\(E_K\)) | −77.0 | mV |
| Leak reversal potential (\(E_L\)) | −54.387 | mV |

## 5. Initial Conditions and External Stimulation

The simulation starts with the following resting membrane potential:

\[
V_0=-65.0\text{ mV}
\]

The initial gating variables are calculated using their steady-state values:

\[
x_0=\frac{\alpha_x(V_0)}
{\alpha_x(V_0)+\beta_x(V_0)}
\]

The external current stimulus is defined as:

\[
I_{\mathrm{ext}}(t)=
\begin{cases}
10\ \mu A/cm^2, & 10\leq t\leq40\text{ ms}\\
0, & \text{otherwise}
\end{cases}
\]

This stimulus allows us to investigate action potential generation during electrical stimulation.

## 6. Numerical Implementation

The four coupled differential equations are solved using:

`scipy.integrate.solve_ivp`

Numerical integration settings:

| Setting | Value |
|---|---|
| Numerical method | RK45 |
| Simulation start | 0 ms |
| Simulation end | 60 ms |
| Number of evaluation points | 3001 |
| Output time interval | 0.02 ms |
| Relative tolerance (`rtol`) | 1e-7 |
| Absolute tolerance (`atol`) | 1e-9 |

### Numerical stability

Two voltage-dependent rate equations contain removable singularities:

- Sodium activation rate, αₘ(V), at −40 mV.
- Potassium activation rate, αₙ(V), at −55 mV.

Analytical limiting values are implemented in the `rates()` function to avoid undefined numerical expressions at these voltages.

The resulting functions were tested around both singularity points and showed smooth behaviour.

## 7. Simulation Results

The simulation successfully generated two action potentials over the 60 ms interval.

### Action potential measurements

| Measurement | Result |
|---|---:|
| Number of action potentials | 2 |
| First spike time | 12.14 ms |
| First peak voltage | +40.263 mV |
| Second spike time | 27.08 ms |
| Second peak voltage | +30.836 mV |
| Maximum membrane voltage | +40.263 mV |
| Minimum membrane voltage | −75.078 mV |

### Gating variable validation

The gating variables remained within their physically meaningful range of 0 to 1.

| Gating variable | Minimum | Maximum |
|---|---:|---:|
| m | 0.0161 | 0.9942 |
| h | 0.0693 | 0.5961 |
| n | 0.3106 | 0.7708 |

### Initial ionic current balance

At the initial membrane potential, the calculated ionic currents were:

| Current | Value (µA/cm²) |
|---|---:|
| Sodium current | −1.220057 |
| Potassium current | +4.399733 |
| Leak current | −3.183900 |
| Net ionic current | −0.004224 |

The small net current indicates that the initial membrane state is close to equilibrium.

The calculated leak reversal potential required for exact initial current balance is approximately −54.401079 mV, compared with the original model parameter of −54.387 mV.

## 8. Conductance Analysis

The simulation also examines how different gating-variable combinations influence sodium and potassium channel conductances.

The open fractions are calculated as:

\[
P_{\mathrm{Na}}=m^3h
\]

\[
P_{\mathrm{K}}=n^4
\]

The corresponding conductances are:

\[
g_{\mathrm{Na,inst}}=g_{\mathrm{Na,max}}P_{\mathrm{Na}}
\]

\[
g_{\mathrm{K,inst}}=g_{\mathrm{K,max}}P_{\mathrm{K}}
\]

Different combinations of gating variables are evaluated to understand their influence on ion-channel conductance.

## 9. Visualizations and Analysis

The notebook includes:

1. Membrane potential versus time.
2. Sodium activation, sodium inactivation and potassium activation dynamics.
3. Action potential detection and quantitative measurements.
4. Ionic current balance analysis.
5. Sodium and potassium conductance calculations.
6. Continuity tests for voltage-dependent rate functions.

## 10. Technologies Used

- **Python 3.11.9**
- NumPy
- SciPy
- Matplotlib
- Pandas
- Jupyter Notebook

## 11. Project Structure

```text
01_Neuron_Dynamics/
│
├── README.md
├── 01_Hodgkin_Huxley.ipynb
└── Hodgkin_Huxley_Model.py
```

## 12. Key Learning Outcomes

Through this project, I explored:

- Mathematical modelling of neuronal electrical activity.
- Coupled nonlinear ordinary differential equations.
- Voltage-dependent ion-channel kinetics.
- Action potential generation and repolarization.
- Numerical integration using the Runge–Kutta method.
- Numerical stability and removable singularities.
- Interpretation of ionic currents and conductance dynamics.

## 13. Future Work

- Investigate the effects of different external current amplitudes.
- Study the relationship between stimulus strength and firing frequency.
- Explore parameter sensitivity in the Hodgkin–Huxley model.
- Extend the model towards coupled neurons and synaptic interactions.

## 14. References

1. Hodgkin, A. L., & Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *The Journal of Physiology*, 117(4), 500–544.

2. Dayan, P., & Abbott, L. F. (2001). *Theoretical Neuroscience: Computational and Mathematical Modeling of Neural Systems*. MIT Press.