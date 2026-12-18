import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

# Parámetros
R_p = 0.1               # radio del protón
theta = np.linspace(0, 2*np.pi, 200)
frames = 200             # número de frames de la animación
cut_frame = 150          # frame donde simulamos corte temporal

# Coordenadas para ondas visibles X,Y,Z sobre el perímetro
x_X = R_p * np.cos(theta)
y_X = R_p * np.sin(theta)
z_X = np.zeros_like(theta)

x_Y = R_p * np.cos(theta + 2*np.pi/3)
y_Y = R_p * np.sin(theta + 2*np.pi/3)
z_Y = np.zeros_like(theta)

x_Z = R_p * np.cos(theta + 4*np.pi/3)
y_Z = R_p * np.sin(theta + 4*np.pi/3)
z_Z = np.zeros_like(theta)

# Nodo central (proyección del origen temporal t0)
x0, y0, z0 = 0,0,0

# Configuración del gráfico
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.set_xlim([-0.15,0.15])
ax.set_ylim([-0.15,0.15])
ax.set_zlim([-0.05,0.05])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z (proyección)')
ax.set_title('Protón: proyección holográfica, 3 ondas visibles sobre perímetro')

# Nodo central
ax.scatter([x0],[y0],[z0], color='black', s=50, label='Nodo t0')

# Líneas iniciales
line_X, = ax.plot([],[],[], color='red', label='Onda X')
line_Y, = ax.plot([],[],[], color='green', label='Onda Y')
line_Z, = ax.plot([],[],[], color='blue', label='Onda Z')

def update(frame):
    # Cada frame dibuja parte de las ondas sobre el perímetro
    idx = frame % len(theta)
    
    line_X.set_data(x_X[:idx], y_X[:idx])
    line_X.set_3d_properties(z_X[:idx])
    
    line_Y.set_data(x_Y[:idx], y_Y[:idx])
    line_Y.set_3d_properties(z_Y[:idx])
    
    line_Z.set_data(x_Z[:idx], y_Z[:idx])
    line_Z.set_3d_properties(z_Z[:idx])
    
    # Después de cut_frame, mostrar dipolos (simulación de corte de T)
    if frame > cut_frame:
        # Dipolos: proyección de la hebra separada
        ax.plot(x_X[idx:], y_X[idx:], z_X[idx:], color='pink', linestyle='--')
        ax.plot(x_Y[idx:], y_Y[idx:], z_Y[idx:], color='lightgreen', linestyle='--')
        ax.plot(x_Z[idx:], y_Z[idx:], z_Z[idx:], color='lightblue', linestyle='--')
    
    return line_X, line_Y, line_Z

ani = FuncAnimation(fig, update, frames=frames, interval=50, blit=False)
plt.legend()
plt.show()
