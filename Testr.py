from PyQt5.QtGui import *
import sys
from PyQt5 import QtGui
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from GameWidgets import *

# Define the original QTransform
original_transform = QTransform()
original_transform.translate(100, 100)
original_transform.rotate(45)

# Define the target QTransform
target_transform = QTransform()

target_transform.translate(200, 200)
target_transform.scale(2, 2)

# Define the point to transform
point = QPointF(50, 0)

# Transform the point from the original transform to the target transform
transformed_point = target_transform.map(original_transform.map(point))

# Print the transformed point
print("Transformed Point:", transformed_point.x(), transformed_point.y())
