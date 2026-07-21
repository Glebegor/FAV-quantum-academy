from IPython.display import display
from qiskit.visualization import plot_bloch_vector
from math import sin, cos, pi
import time
from PIL import Image
import io

# Generate the Bloch vector images
bloch_vector_1 = plot_bloch_vector([sin(pi/4), 0, cos(pi/4)])
bloch_vector_2 = plot_bloch_vector([1, pi/4, 0], coord_type='spherical')

# Save the images to a byte buffer
buf1 = io.BytesIO()
bloch_vector_1.savefig(buf1, format='png')
buf1.seek(0)

buf2 = io.BytesIO()
bloch_vector_2.savefig(buf2, format='png')
buf2.seek(0)

# Open the images with Pillow and display them
img1 = Image.open(buf1)
img2 = Image.open(buf2)

img1.show()
