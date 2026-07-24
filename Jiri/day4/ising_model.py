import numpy as np
import matplotlib.pyplot as plt

# Parameters
N = 50              # Lattice size (N x N)
T = 1.5             # Temperature (Tc for 2D is ~2.269) # 1.5 2.269 3.5 273
J = 1.0             # Coupling constant
steps = 20000       # Number of Monte Carlo steps
display_interval = 100  # Update display every N steps

# Initialize random spin lattice (+1 or -1)
spins = np.random.randint(0, 2, size=(N, N)) * 2 - 1

# Create figure and axis for live updating
fig, ax = plt.subplots(figsize=(8, 8))
plt.ion()  # Turn on interactive mode

# Simulation loop
for step in range(steps):
    # Pick a random spin
    i = np.random.randint(N)
    j = np.random.randint(N)
    
    # Periodic boundary conditions indices
    i_above = (i - 1) % N
    i_below = (i + 1) % N
    j_left = (j - 1) % N
    j_right = (j + 1) % N
    
    # Sum of neighboring spins
    neighbors = spins[i_above, j] + spins[i_below, j] + \
                spins[i, j_left] + spins[i, j_right]
    
    # Energy change (Delta E) from flipping the chosen spin
    dE = 2 * J * spins[i, j] * neighbors
    
    # Metropolis criterion
    if dE < 0 or np.random.random() < np.exp(-dE / T):
        spins[i, j] = -spins[i, j]
    
    # Update display every display_interval step
    if (step + 1) % display_interval == 0:
        ax.clear()
        ax.imshow(spins, cmap='gray', origin='upper')
        ax.set_title(f'Ising Model at T = {T:.2f} (Step {step + 1}/{steps})')
        plt.pause(0.01)

plt.ioff()  # Turn off interactive mode
plt.show()
