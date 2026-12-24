# Synaptic Transmission

## Overview

This project implements a simplified conductance-based chemical synapse model using Python. It investigates how neurotransmitter input activates postsynaptic receptors and produces changes in the postsynaptic membrane potential.

The model demonstrates excitatory postsynaptic potentials (EPSPs) and provides a computational foundation for studying neuronal communication.

## Objectives

- Understand the basic mechanism of chemical synaptic transmission.
- Model neurotransmitter-dependent receptor activation.
- Simulate postsynaptic membrane potential changes.
- Study synaptic current and excitatory postsynaptic potentials.
- Develop a foundation for connecting synaptic models with neuronal dynamics.

## Mathematical Model

### 1. Synaptic receptor activation

The receptor activation variable is described by:

ds/dt = αs T(t)(1 − s) − βs s

Where:
- s: normalized synaptic receptor activation
- αs: receptor activation rate
- βs: receptor deactivation rate
- T(t): neurotransmitter input

### 2. Synaptic current

I_syn = g_syn s (V − E_syn)

Where:
- g_syn: maximum synaptic conductance
- V: postsynaptic membrane potential
- E_syn: synaptic reversal potential

### 3. Postsynaptic membrane dynamics

C_m dV/dt = −I_L − I_syn

The leak current is:

I_L = g_L(V − E_L)

## Implementation

The model is implemented in Python using numerical integration with SciPy.

The notebook includes:
- Synaptic parameter initialization
- Simplified neurotransmitter input
- Receptor activation dynamics
- Postsynaptic membrane voltage simulation
- Visualization of simulation results

## Technologies Used

- Python
- NumPy
- SciPy
- Matplotlib
- Jupyter Notebook

## Biological Interpretation

The model demonstrates how neurotransmitter input can activate postsynaptic receptors and generate an excitatory postsynaptic response.

It is a simplified phenomenological model and does not explicitly simulate calcium-dependent vesicle release, neurotransmitter diffusion, or individual receptor kinetics.

## Future Work

- Investigate the effect of synaptic conductance on EPSP amplitude.
- Model inhibitory synaptic transmission.
- Explore different synaptic response kinetics.
- Couple the synaptic model with a Hodgkin–Huxley neuron.
- Extend the model towards synaptic plasticity.