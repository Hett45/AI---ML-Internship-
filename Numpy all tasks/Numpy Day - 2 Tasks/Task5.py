"""
Task 5. Predict the shape
For each pair of shapes write down the result shape, or "error", before you check: (a) (3, 1) and (4,), (b) (5, 4) and (4,), (c) (5, 4) and (5,), (d) (5, 4) and (5, 1), (e) (3,) and (3, 1), (f) (2, 3, 4) and (3, 1), (g) (2, 3) and (2,). Then check all seven with np.broadcast_shapes inside a loop with try and except ValueError. How many did you get right?

"""

import numpy as np

shape_pairs = [
    ((3, 1), (4,)),
    ((5, 4), (4,)),
    ((5, 4), (5,)),
    ((5, 4), (5, 1)),
    ((3,), (3, 1)),
    ((2, 3, 4), (3, 1)),
    ((2, 3), (2,))
]

my_predictions = [
    (3, 4),
    (5, 4),
    "error",
    (5, 4),
    (3, 3),
    (2, 3, 4),
    "error"
]

correct = 0

print("----- BROADCASTING SHAPE CHECK -----")

for i, (shape1, shape2) in enumerate(shape_pairs):

    try:
        result = np.broadcast_shapes(shape1, shape2)

    except ValueError:
        result = "error"

    is_correct = my_predictions[i] == result

    if is_correct:
        correct += 1

    print(f"\nCase {i + 1}:")
    print("Shapes:", shape1, "and", shape2)
    print("Predicted:", my_predictions[i])
    print("Actual:", result)
    print("Correct:", is_correct)


print("\n----- FINAL SCORE -----")
print("Correct Predictions:", correct, "/ 7")