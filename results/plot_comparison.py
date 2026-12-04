import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

pre = np.loadtxt("results/pre_layout_ac.dat")
post = np.loadtxt("results/post_layout_ac.dat")

fig, ax = plt.subplots(figsize=(10, 6))

ax.semilogx(pre[:, 0], pre[:, 1],
            label="Pre-layout", linewidth=2)

ax.semilogx(post[:, 0], post[:, 1],
            label="Post-layout (PEX)", linewidth=2)

ax.axvline(69.1598e6, linestyle="--",
           color="tab:blue", alpha=0.6,
           label="Pre-layout BW: 69.16 MHz")

ax.axvline(38.4748e6, linestyle="--",
           color="tab:orange", alpha=0.6,
           label="Post-layout BW: 38.47 MHz")

ax.set_title("SKY130 CMOS Differential Amplifier\nPre-Layout vs. Post-Layout Frequency Response")
ax.set_xlabel("Frequency (Hz)")
ax.set_ylabel("Voltage Gain (dB)")
ax.grid(True, which="both", alpha=0.25)
ax.legend()

fig.tight_layout()
fig.savefig("results/frequency_response.png", dpi=300)
plt.close(fig)

print("Frequency response plot generated successfully.")
