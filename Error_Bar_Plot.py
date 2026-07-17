import matplotlib.pyplot as plt
import numpy as np

# Sample data
x = np.linspace(0, 10, 10)
y = np.sin(x)
y_err = 0.1 + 0.1 * np.sqrt(x)
y_err2 = 0.1 + 0.1 * np.sqrt(x) / 2

# Create figure
fig, ax = plt.subplots(figsize=(10, 6))
fig.patch.set_facecolor('#f2f2f2')
ax.set_facecolor('#fcfcfc')

# Error bars
ax.errorbar(
    x, y,
    yerr=y_err,
    fmt='o',
    color='royalblue',
    capsize=6,
    capthick=2,
    elinewidth=2,
    markersize=8,
    label='Error bars'
)

ax.errorbar(
    x, y + 0.5,
    yerr=[y_err2, y_err],
    fmt='s',
    color='crimson',
    capsize=6,
    capthick=2,
    elinewidth=2,
    markersize=8,
    label='Asymmetric error bars'
)

ax.errorbar(
    x, y + 1,
    yerr=[y_err, y_err2],
    fmt='^',
    color='forestgreen',
    capsize=6,
    capthick=2,
    elinewidth=2,
    markersize=8,
    label='Reversed asymmetric'
)

# Trend lines
ax.plot(x, y, '--', color='royalblue', alpha=0.5)
ax.plot(x, y + 0.5, '--', color='crimson', alpha=0.5)
ax.plot(x, y + 1, '--', color='forestgreen', alpha=0.5)

# Reference line
ax.axhline(0, color='black', linestyle='--', linewidth=1)

# Value labels
for i in range(len(x)):
    ax.text(x[i], y[i]+0.08, f'{y[i]:.2f}',
            fontsize=8, ha='center', color='blue')

# Labels and title
ax.set_xlabel("X-axis", fontsize=12, fontweight='bold')
ax.set_ylabel("Y-axis", fontsize=12, fontweight='bold')
ax.set_title("Enhanced Error Bar Plot", fontsize=18, fontweight='bold')

# Grid
ax.minorticks_on()
ax.grid(True, which='major', linestyle='--', alpha=0.7)
ax.grid(True, which='minor', linestyle=':', alpha=0.4)

# Legend
ax.legend(loc='lower left', frameon=True, shadow=True, fontsize=10)

plt.tight_layout()
plt.show()