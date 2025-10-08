import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

# Define the 8 vertices of a cube centered at origin with side length 2
vertices = np.array([
    [-1, -1, -1],  # vertex 0
    [ 1, -1, -1],  # vertex 1
    [ 1,  1, -1],  # vertex 2
    [-1,  1, -1],  # vertex 3
    [-1, -1,  1],  # vertex 4
    [ 1, -1,  1],  # vertex 5
    [ 1,  1,  1],  # vertex 6
    [-1,  1,  1]   # vertex 7
])

# Define the 12 edges of the cube (pairs of vertex indices)
edges = [
    [0, 1], [1, 2], [2, 3], [3, 0],  # bottom face
    [4, 5], [5, 6], [6, 7], [7, 4],  # top face
    [0, 4], [1, 5], [2, 6], [3, 7]   # connecting edges
]

def interpolate_edge_points(edge_start, edge_end, num_points=20):
    """Generate points along an edge from start to end vertex"""
    points = []
    for i in range(num_points):
        t = i / (num_points - 1) if num_points > 1 else 0
        point = edge_start + t * (edge_end - edge_start)
        points.append(point)
    return points

def create_cube_path():
    """Create a path that traverses all edges of the cube"""
    path = []
    
    for edge in edges:
        start_vertex = vertices[edge[0]]
        end_vertex = vertices[edge[1]]
        edge_points = interpolate_edge_points(start_vertex, end_vertex)
        path.extend(edge_points)
        
    return np.array(path)

# Generate the complete path
cube_path = create_cube_path()

# Set up the figure and axis
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# Plot the cube edges
for edge in edges:
    start = vertices[edge[0]]
    end = vertices[edge[1]]
    ax.plot([start[0], end[0]], [start[1], end[1]], [start[2], end[2]], 'b-', alpha=0.5, linewidth=2)

# Initialize the ball
ball, = ax.plot([], [], [], 'ro', markersize=10, label='Ball')

# Set axis properties
ax.set_xlim([-2, 2])
ax.set_ylim([-2, 2])
ax.set_zlim([-2, 2])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Ball Traversing Cube Edges')
ax.legend()

# Animation function
def animate(frame):
    # Get the current position based on the frame
    idx = frame % len(cube_path)
    current_pos = cube_path[idx]
    
    # Update the ball position
    ball.set_data([current_pos[0]], [current_pos[1]])
    ball.set_3d_properties([current_pos[2]])
    
    return ball,

# Create the animation
ani = FuncAnimation(fig, animate, frames=len(cube_path), interval=50, blit=True, repeat=True)

# Show the animation
plt.show()

# Keep the window open (this is important when running from command line)
print("Animation is running. Close the window to exit.")