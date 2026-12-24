# Synaptic Plasticity: Spike-Timing-Dependent Plasticity (STDP)

## Overview

This project explores synaptic plasticity through computational modelling of Spike-Timing-Dependent Plasticity (STDP).

It includes a coupled Hodgkin–Huxley neuron model to investigate how presynaptic activity influences postsynaptic firing and how the relative timing of neuronal spikes changes synaptic strength.

## Objectives

- Understand the computational principles of synaptic plasticity.
- Implement a pair-based STDP learning rule.
- Couple presynaptic and postsynaptic Hodgkin–Huxley neurons.
- Investigate the relationship between spike timing and synaptic weight changes.
- Study synaptic weight evolution across repeated simulation trials.

## Mathematical Model

### 1. Spike-Timing-Dependent Plasticity

The change in synaptic weight depends on the relative timing of presynaptic and postsynaptic spikes.

Define:

Δt = t_post − t_pre

For a pair-based STDP rule:

- If Δt > 0, synaptic potentiation (LTP) occurs.
- If Δt < 0, synaptic depression (LTD) occurs.

### 2. Coupled Neuron Model

The presynaptic and postsynaptic neurons are modelled using Hodgkin–Huxley membrane dynamics.

Synaptic activation connects the two neurons, allowing presynaptic activity to influence the postsynaptic membrane potential.

## Experiments

### Experiment 1: Coupled Hodgkin–Huxley Neurons

Simulates presynaptic and postsynaptic neuronal activity and investigates synaptic transmission.

### Experiment 2: STDP Weight Update

Calculates synaptic weight changes using the relative timing of pre- and postsynaptic spikes.

### Experiment 3: Repeated-Trial Learning

Investigates synaptic weight evolution over repeated simulation trials.

The implemented spike-timing pattern produces cumulative synaptic depression.

### Experiment 4: Synaptic Strength Analysis

Investigates how changes in synaptic weight and conductance influence postsynaptic neuronal responses.

## Technologies Used

- Python
- NumPy
- SciPy
- Matplotlib
- Jupyter Notebook

## Repository Contents

- `STDP/02_Coupled_HH_STDP.ipynb`: Coupled Hodgkin–Huxley neurons and STDP-based synaptic weight updates.
- `STDP/03_Spike_Timing_Dependent_Plasticity.ipynb`: Mathematical and computational investigation of spike-timing-dependent plasticity.

## Limitations

The current implementation uses a simplified pair-based STDP rule and a computationally modelled synapse. It does not represent every biological mechanism involved in synaptic plasticity.

## Future Work

- Investigate different pre- and postsynaptic spike-timing patterns.
- Compare long-term potentiation and long-term depression.
- Study the effects of STDP parameters on synaptic weight evolution.
- Explore more biologically detailed synaptic mechanisms.
- Investigate connections between synaptic plasticity and learning.