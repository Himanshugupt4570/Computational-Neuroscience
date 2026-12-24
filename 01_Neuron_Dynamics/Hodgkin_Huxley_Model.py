import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp 
C_m = 1.0
# C_m: Membrane capacitance
# Unit: microfarads per square cectimetre(uF/cm^2)
# It determine how much electrical change is required to change the membrane potantial.

g_Na = 120.0
# g_Na: Maximum sodium conductance.
# Unit: mS/cm^2
# Controls the maximum capacity of sodium channels to conduct sodium ions.

g_K = 36.0
# g_K: Maximum potassium conductance.
# Unit: mS/cm^2
# Controls the maximum capacity of potassium channels to conduct potassium ions.

g_L = 0.3
# g_L: Leak conductance.
# Unit: mS/cm^2
# Represent passive ionic movement through leak channels.

E_Na = 50.0
# E_Na: Sodium revesal potential (mV).
# The membrane potential at which sodium current becomes zero.

E_K = -77.0
# E_k: Potassium reveral potential (mV).
# The membrane potential at which potassium current becomes zero.

E_L = -54.387
# E_L: Leak reversal potential (mV).
# The membrane potential at which leak current becomes zero.

# Ion channel rate function
# It calculate voltage-dependent transiton rates
# for sodium and potassium ion-channel gates.
# Input:
# V = Membrane potential in millivolts
# Output:
# am, bm, ah, an, bn = Six transition rates.

def rates(V):

    # Sodium activation rates
    x_m = V + 40

    if np.isclose(x_m, 0.0, atol=1e-7):
        am = 1.0
    else:
        am = 0.1 * x_m / (-np.expm1(-x_m / 10))

    bm = 4.0 * np.exp(-(V + 65) / 18)

    # Sodium inactivation rates
    ah = 0.07 * np.exp(-(V + 65) / 20)

    bh = 1.0 / (1.0 + np.exp(-(V + 35) / 10))

    # Potassium activation rates
    x_n = V + 55

    if np.isclose(x_n, 0.0, atol=1e-7):
        an = 0.1
    else:
        an = 0.01 * x_n / (-np.expm1(-x_n / 10))

    bn = 0.125 * np.exp(-(V + 65) / 80)

    return am, bm, ah, bh, an, bn

# External current stimulus

# Defines the external electrical current applied to the neuron.
# Input:
# t = Simulation time in milliseconds.
# Output:
# External current in microamperes/cm^2.

def stimulus(t):
    if 10 <= t <= 40:
        return 10.
        # Apply a constant current of 10 uA/cm^2 between 10 ms and 40 ms.
    return 0.0
    # No external current outside the stimulation period.
    
# Hodgkin-Huxley Differential Equations
"""
Define the four coupled Hodgkin-Hexley differential equations.

Input:
    t = Current simulation time.
    y = State vector [V, m , h, n].

Output:
    Derivative [dv/dt, dm/dt, dh/dt, dn/dt].    
"""
def hh_model(t, y):
    
    # Extract the four state variables from the state vector.
    V, m, h, n = y
    
    # Calculate six voltage-dependent transition rates.
    am, bm, ah, bh, an, bn = rates(V)
    
    # Calculate sodium current.
    I_Na = g_Na * (m ** 3) * h * (V - E_Na)
    # m^3: Three activation gates must be open.
    # h: Sodium inactivation gate must be available.
    # (V - E_Na): Sodium driving force.
    
    # Calculate potassium current.
    I_K = g_K * (n ** 4) * (V - E_K)
    # n^4: Four activation gates must be open.
    # (V - E_K): Potassium driving force.
    
    # Calculate leak current.
    I_L = g_L * (V - E_L)
    # Leak current depends on membrane potential and leak reversal potential.
    
    # Get external current at the current simulation time.
    I_ext = stimulus(t)
    
    # Membrane potential difference equation.
    dV_dt = (I_ext - I_Na - I_K - I_L) / C_m
    
    # Sodium activation gate differential equation.
    dm_dt = am * (1 - m) - bm * m
    # Opening rate minus closing rate of activation gate m.
    
    # Sodium inactivation gate differential equation.
    dh_dt = ah * (1 - h) - bh * h
    # Recovery rate minus inactivation rate of gate h.
    
    # Potassium activation gate differential equation.
    dn_dt = an * (1 - n) - bn * n
    # Opening rate minus closing rate of potassium gate n.
    
    return [dV_dt, dm_dt, dh_dt, dn_dt]

# Initial Conditions

V0 = -65.0
# V0: Initial resting membrane potential in milivolts.

# Calculate the transition rates at the resting potential.
am, bm , ah, bh, an, bn = rates(V0)

# Initial sodium activation gate value.
m0 = am / (am + bm)

# Initial sodium inactivation gate value.
h0 = ah / (ah + bh)

# Initial potassium activation gate value.
n0 = an / (an + bn)

# Combine all initial state variables into one array.
y0 = [V0, m0, h0, n0]


# Define Simulation Time

t_start = 0.0
# Starting simulation time in milliseconds.

t_end = 60.0
# Ending simulation time in milliseconds.

time = np.linspace(t_start, t_end, 3001)
# Create 3001 equally spaced time points.
# Time interval = 0.02 ms.

# Numerical Solution

solution = solve_ivp(
    hh_model,               # System of differential equations.
    [t_start, t_end],       # Simulation time interval.
    y0,                     # Initial Conditions.
    t_eval=time,            # Times at whit solution is stored.
    method="RK45",          # Explicit Runge-Kutta neumerical method.
    rtol=1e-7,              # Relativecnumerical tolerence.
    atol=1e-9               # Absolute numerical tolerance.   
    
)

# Check whether numerical integration was successful.
if not solution.success:
    raise RuntimeError(solution.message)

# Extract numerical solutions for all four state variables.
V = solution.y[0]
# V: Membrane potential over time.

m = solution.y[1]
# m: Sodium activation gate over time.

h = solution.y[2]
# h: Sodium inactivation gate over time.

n = solution.y[3]
# n: Potassium activation gate over time.

# Display simulation information.
print("Hodgkin-Huxley simulation completed!")
print("Number of time points:", len(solution.t))
print("Simulation duration:", t_end, "ms")

