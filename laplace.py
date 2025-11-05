# Interactively plot the laplace distribution with different scale parameters with plotly in html
import numpy as np
import plotly.graph_objects as go
from scipy.stats import laplace
import plotly.io as pio
# Set default renderer to open in browser
pio.renderers.default = "browser"
# Define the x range
x = np.linspace(-100, 100, 1000)
# Define different scale parameters
scales = [0.5, 1, 2, 3]
# Create a figure
fig = go.Figure()
# Add a trace for each scale parameter
for scale in scales:
    y = laplace.pdf(x, scale=scale)
    fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name=f'Scale = {scale}'))
# Update layout
fig.update_layout(
    title='Laplace Distribution with Different Scale Parameters',
    xaxis_title='x',
    yaxis_title='Probability Density Function',
    legend_title='Scale Parameters'
)
# write to html file
fig.write_html("laplace_distribution.html")
# Show the plot
fig.show()
