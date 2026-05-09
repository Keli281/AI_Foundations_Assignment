# AI Foundations Assignment

## Task One: MNIST Digit Classification
- **Part (a)**: Successfully downloaded and loaded MNIST dataset
- **Part (b)**: Built neural network to classify digits 0-9 with 97.5% accuracy

### Files:
- `task_one_part_a_download.py` - Downloads and loads MNIST dataset
- `task_one_mnist.py` - Complete digit classifier model
- `task_one_visualization.py` - Generates visual proof of predictions
- `mnist_results.png` - Sample predictions showing model accuracy

## Task Two: Constraint Satisfaction Problems

### Task 2(a): Australia Map Coloring
- Colored 7 Australian regions using 3 colors (Blue, Red, Green)
- No adjacent regions share the same color
- Found 12 valid solutions

### Task 2(b): Nairobi Sub-counties Coloring  
- Colored 17 Nairobi sub-counties with minimum colors (3 colors)
- Used real geographic adjacency relationships
- Verified all 62 adjacent pairs have different colors

### Files:
- `task_two_australia.py` - Australia map coloring solution
- `task_two_nairobi.py` - Nairobi sub-counties coloring solution

## How to Run:
1. Install dependencies: `pip install tensorflow matplotlib scikit-learn python-constraint`
2. Run each Python file individually

## Results:
- MNIST Test Accuracy: **97.46%**
- Australia: **12 valid colorings** with 3 colors  
- Nairobi: **3 colors minimum** for 17 sub-counties