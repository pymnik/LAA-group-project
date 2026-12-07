import numpy as np
import numpy.linalg as la
import matplotlib.pyplot as plt

a,b,c,d,e = 99999

lasse = np.transpose(np.array([[1.7, 1.9, -1.2, 2, -1.6, -2, 1.6, 2, 0.2, -1.1]]))
gustavs = np.transpose(np.array([[0.5, -1, 0.7, -0.5, 0, -2, 1, 1.3, 0.8, -1.5]]))
nikita = np.transpose(np.array([[-0.5, 1.4, -1.3, 0.2, 0.9, -1.9, 1.6, -1.4, -0.5, -0.8]]))
parnav = np.transpose(np.array([[0.5, 1.3, 1.5, 0, 1.7, -1.5, -0.5, 2, 1, -2]]))
sebastian = np.transpose(np.array([[2, a, 0, b, 1, c, -1, d, -1.7, e]]))

scores = [lasse, gustavs, nikita, parnav, sebastian]

origin = np.array([[2, 0, 0, 0, 0, 0, 0, 0, 0, 0]])
origin_5 = np.array([[2, 0, 0, 0, 0]])
scores_5 = [s[::2, :] for s in [lasse, gustavs, nikita, parnav, sebastian]]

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
    angles.append(angle_between(origin_5, scores_5[i]))


weights = []
angles_weights = angles[:-1]

for i in range(len(angles_weights)):
    max_angle = max(angles_weights)
    seb_angle = angles[-1]
    delta = max_angle - seb_angle
    intermediate = []
    for j in range(len(angles_weights)):
        intermediate.append((angles_weights[j] - max_angle)/(delta))
    sum = np.sum(intermediate)
    for j in range(len(intermediate)):
        intermediate[j] = intermediate[j]/sum
    weights.append(intermediate[i])

print("Weights:", weights)
print("sum:", np.sum(weights))


indexes = [1,3,5,7,9]

for i in indexes:
    sebastian[i] = lasse[i] * weights[0] + gustavs[i] * weights[1] + nikita[i] * weights[2] + parnav[i] * weights[3]

print(str(sebastian))


names = ["Lasse", "Gustavs", "Nikita", "Parnav", "Sebastian"]

fig, ax = plt.subplots(figsize=(6, 6))

# Reference vector along the x-axis
ax.plot([0, 2], [0, 0], "k--", linewidth=1.5, label="Reference (2, 0)")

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
ax.set_title("Angle to reference vector")
ax.legend(loc="lower right", fontsize=8)
plt.show()