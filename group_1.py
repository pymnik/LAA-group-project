import numpy as np
import numpy.linalg as la
import matplotlib.pyplot as plt

nan = np.nan

lasse = np.array([2, -1, -2, -1, 0, 0, 2, -1, 1, 0])
gustavs = np.array([2, 0, 1, 0, -1, nan, nan, nan, nan, nan])
nikita = np.array([1, 0, 0, 2, -2, 2, 2, -2, -1, 2])
pranav = np.array([0, 1, 0, -1, -1, 0, 1, -2, 2, 2])
sebastian = np.array([1, 2, 1, 0, 0, -1, 1, -2, 0, 1])
true_gustavs = [2, 0, 1, 0, -1, 2, 1, -2, 1, 1]

scores = [lasse, nikita, sebastian, pranav, gustavs]
names = ["Lasse", "Nikita", "Sebastian", "Pranav", "Gustavs"]

true_scores = [lasse, nikita, sebastian, pranav, true_gustavs]

scores_5 = [s[0:5] for s in [lasse, nikita, sebastian, pranav, gustavs]]

#Gustav's bullshit -------
vectors_classic = np.array([lasse, true_gustavs, nikita, pranav, sebastian])
mean_classic = vectors_classic.mean(axis=0)

print('mean full vec= ', mean_classic)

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

# for full vecs

def typical_finder_classic(mean, true_scores):
    min = 200
    closest = 'sigma'
    for i in range(len(scores)):
        between = angle_between(mean, true_scores[i])
        if (between < min):
            min = between
            closest = true_scores[i]
            closest_name = names[i]
    return closest, closest_name

def extreme_finder_classic(mean, true_scores):
    max = 0
    extreme = 'sigma'
    for i in range(len(scores)):
        between = angle_between(mean, true_scores[i])
        if (between > max):
            max = between
            extreme = true_scores[i]
            extreme_name = names[i]
    return extreme, extreme_name

mean_mini = np.array(scores_5).mean(axis=0)

print('mean mini vec= ', mean_mini)

# for the half finished vecs
def typical_finder_mini(mean, true_scores):
    min = 200
    closest = np.array([0, 0, 0, 0, 0])
    for i in range(len(scores)):
        between = angle_between(mean, true_scores[i])
        if (between < min):
            min = between
            closest = true_scores[i]
            closest_name = names[i]
    return closest, closest_name

def extreme_finder_mini(mean, true_scores):
    max = 0
    extreme = np.array([0, 0, 0, 0, 0])
    for i in range(len(scores)):
        between = angle_between(mean, true_scores[i])
        if (between > max):
            max = between
            extreme = true_scores[i]
            extreme_name = names[i]
    return extreme, extreme_name

closest_mini, closest_name_mini = typical_finder_mini(mean_mini, scores_5)
closest_classic, closest_name_classic = typical_finder_classic(mean_classic, true_scores)
extreme_mini, extreme_name_mini = extreme_finder_mini(mean_mini, scores_5)
extreme_classic, extreme_name_classic = extreme_finder_classic(mean_classic, true_scores)

print('Yo closest vec for unknown vecs is', closest_name_mini, closest_mini)
print('Yo closest vec for full vecs is', closest_name_classic, closest_classic)
print('Yo most extreme vec for unknown vecs is', extreme_name_mini, extreme_mini)
print('Yo most extreme vec for full vecs is', extreme_name_classic, extreme_classic)

#end of Gustav's bullshit -------

weights = []
angles_weights = angles[:-1]

for i in range(len(angles_weights)):
    max_angle = max(angles_weights)
    sec_angle = angles[-1]
    delta = max_angle - sec_angle
    intermediate = []
    for j in range(len(angles_weights)):
        intermediate.append((angles_weights[j] - max_angle)/(delta))
    sum = np.sum(intermediate)
    for j in range(len(intermediate)):
        intermediate[j] = intermediate[j]/sum
    weights.append(intermediate[i])

indexes = [5, 6, 7, 8, 9]

for i in indexes:
    gustavs[i] = round(lasse[i] * weights[0] + nikita[i] * weights[1] + sebastian[i] * weights[2] + pranav[i] * weights[3])

print('Estimated vector = ', str(gustavs))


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