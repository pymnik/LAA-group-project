import numpy as np
import numpy.linalg as la
import matplotlib.pyplot as plt

nan = np.nan

lasse = np.array([2, -1, -2, -1, 0, 0, 2, -1, 1, 0])
gustavs = np.array([2, 0, 1, 0, -1, 2, 1, -2, 1, 1])
nikita = np.array([1, 0, 0, 2, -2, 2, 2, -2, -1, 2])
pranav = np.array([0, 1, 0, -1, -1, 0, 1, -2, 2, 2])
sebastian = np.array([1, 2, 1, 0, 0, -1, 1, -2, 0, 1])

scores = [lasse, nikita, sebastian, pranav, gustavs]

scores_5 = [s[0:5] for s in [lasse, nikita, sebastian, pranav, gustavs]]


def angle_between(v1, v2):
    dot_product = np.dot(v1, v2)
    norm_v1 = np.linalg.norm(v1)
    norm_v2 = np.linalg.norm(v2)
    cos_theta = dot_product / (norm_v1 * norm_v2)
    angle_rad = np.arccos(np.clip(cos_theta, -1.0, 1.0))
    angle_deg = np.degrees(angle_rad)
    return angle_deg

angles = []
for i in range(len(scores_5)):
    angles.append(angle_between(scores_5[-1], scores_5[i]))


names = ["Lasse", "Nikita", "Sebastian", "Pranav", "Gustavs"]

fig, ax = plt.subplots(figsize=(6, 6))

for name, deg in zip(names, angles):
    deg = float(np.squeeze(deg))
    rad = np.radians(deg)
    x, y = 2 * np.cos(rad), 2 * np.sin(rad)
    ax.plot([0, x], [0, y], linewidth=2, label=f"{name}: {deg:.1f}°")
    ax.annotate(name, (x, y), textcoords="offset points", xytext=(5, 5))

ax.axhline(0, color="gray", linewidth=0.5)
ax.axvline(0, color="gray", linewidth=0.5)
ax.set_xlim(-2.5, 2.5)
ax.set_ylim(-2.5, 2.5)
ax.set_aspect("equal")
ax.grid(True, alpha=0.3)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title("Angle to Gustavs vector")
ax.legend(loc="lower right", fontsize=8)
plt.show()