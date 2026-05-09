# Task 2(a): Australia map coloring using EXACTLY 3 colors
import matplotlib.pyplot as plt
from constraint import Problem
from matplotlib.patches import Polygon, Circle, FancyBboxPatch
from matplotlib.patches import Patch as MPLPatch
import numpy as np

print("=" * 60)
print("TASK 2(a): AUSTRALIA MAP - 3 COLORS")
print("=" * 60)

# ============ AUSTRALIA MAP ============
australian_states = {
    'Western Australia': {
        'coords': [(112, -13), (129, -13), (129, -35), (112, -35)],
        'neighbors': ['Northern Territory', 'South Australia']
    },
    'Northern Territory': {
        'coords': [(129, -11), (138, -11), (138, -26), (129, -26)],
        'neighbors': ['Western Australia', 'Queensland', 'South Australia']
    },
    'Queensland': {
        'coords': [(138, -10), (153, -10), (153, -29), (138, -29)],
        'neighbors': ['Northern Territory', 'South Australia', 'New South Wales']
    },
    'South Australia': {
        'coords': [(129, -26), (141, -26), (141, -38), (129, -38)],
        'neighbors': ['Western Australia', 'Northern Territory', 'Queensland', 'New South Wales']
    },
    'New South Wales': {
        'coords': [(141, -28), (153, -28), (153, -37), (141, -37)],
        'neighbors': ['Queensland', 'South Australia']
    }
}

# Use exactly 3 colors
colors = ['Blue', 'Red', 'Green']
color_rgb = {'Blue': '#3498db', 'Red': '#e74c3c', 'Green': '#2ecc71'}

# Create CSP problem
problem = Problem()
for state in australian_states.keys():
    problem.addVariable(state, colors)

# Add constraints
for state, info in australian_states.items():
    for neighbor in info['neighbors']:
        problem.addConstraint(lambda a, b: a != b, (state, neighbor))

# Get solution
solutions = problem.getSolutions()
coloring_australia = solutions[0]

print(f"\n✓ Found {len(solutions)} valid colorings with 3 colors")
print("\nAustralia Coloring Solution:")
for state, color in coloring_australia.items():
    print(f"  {state:25} → {color}")

# Draw Australia map
fig, ax1 = plt.subplots(1, 1, figsize=(12, 8))

for state, info in australian_states.items():
    coords = info['coords']
    poly = Polygon(coords, closed=True, facecolor=color_rgb[coloring_australia[state]], 
                   edgecolor='black', linewidth=2, alpha=0.7)
    ax1.add_patch(poly)
    
    centroid_x = np.mean([c[0] for c in coords])
    centroid_y = np.mean([c[1] for c in coords])
    ax1.text(centroid_x, centroid_y, state.replace(' ', '\n'), 
            ha='center', va='center', fontweight='bold', fontsize=9,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

# Add Tasmania
tasmania = Polygon([(145, -44), (148, -44), (148, -40), (145, -40)], 
                   closed=True, facecolor='#95a5a6', edgecolor='black', alpha=0.5)
ax1.add_patch(tasmania)
ax1.text(146.5, -42, 'Tasmania', ha='center', va='center', fontsize=8)

ax1.set_xlim(110, 155)
ax1.set_ylim(-45, -8)
ax1.set_title('Australia Map - 3 Color Solution\n(Adjacent states have different colors)', 
              fontsize=14, fontweight='bold')
ax1.set_xlabel('Longitude')
ax1.set_ylabel('Latitude')
ax1.grid(True, alpha=0.3)

legend_elements = [MPLPatch(facecolor=color_rgb[c], label=c, alpha=0.7) for c in colors]
ax1.legend(handles=legend_elements, loc='lower left')

plt.tight_layout()
plt.show()

