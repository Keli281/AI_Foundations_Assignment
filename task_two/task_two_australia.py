# Task 2(a): Map of Australia coloring using 3 colors
from constraint import Problem

# Create a problem instance
problem = Problem()

# Define the regions (states/territories)
regions = ['WA', 'NT', 'Q', 'SA', 'NSW', 'V', 'T']

# Define the 3 colors
colors = ['Blue', 'Red', 'Green']

# Add variables (each region can take any color)
for region in regions:
    problem.addVariable(region, colors)

# Define the adjacency constraints (neighbors)
neighbors = [
    ('WA', 'NT'), ('WA', 'SA'),
    ('NT', 'Q'), ('NT', 'SA'),
    ('Q', 'SA'), ('Q', 'NSW'),
    ('SA', 'NSW'), ('SA', 'V'),
    ('NSW', 'V'),
    ('V', 'T')
]

# Add constraints: adjacent regions must have different colors
for region1, region2 in neighbors:
    problem.addConstraint(lambda a, b: a != b, (region1, region2))

# Get all solutions
solutions = problem.getSolutions()

# Display results
print("=" * 60)
print("Task 2(a): Australia Map Coloring")
print("=" * 60)
print(f"Colors available: {colors}")
print(f"Number of regions: {len(regions)}")
print(f"Number of solutions found: {len(solutions)}\n")

# Show first 3 solutions
print("Example solutions (first 3):\n")
for i, solution in enumerate(solutions[:3], 1):
    print(f"Solution {i}:")
    for region in regions:
        print(f"  {region}: {solution[region]}")
    print()

print("✓ All solutions ensure no adjacent regions share the same color!")