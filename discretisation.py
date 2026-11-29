import numpy as np

edges_x = [-0.162964, -0.03777, 0.03777, 0.162964]
edges_y = [0.06076, 0.27673, 0.757376, 1.262247]
edges_vx = [-0.381511, -0.065892, 0.065892, 0.381511]
edges_vy = [-0.842859, -0.534172, -0.235628, -0.057442]
edges_angle = [-0.167055, -0.031221, 0.031221, 0.167055]
edges_vangle = [-0.049855, 0.049855]

N_STATES = 5 * 5 * 5 * 5 * 5 * 3 * 4    # x, y, vx, vy, angle, v_angle, left, right = 37 500

def discretize(obs):
    ix  = np.digitize(obs[0], edges_x)        # 0..4
    iy  = np.digitize(obs[1], edges_y)        # 0..4
    ivx = np.digitize(obs[2], edges_vx)       # 0..4
    ivy = np.digitize(obs[3], edges_vy)       # 0..4
    ia  = np.digitize(obs[4], edges_angle)    # 0..4
    iva = np.digitize(obs[5], edges_vangle)   # 0..2
    left  = int(obs[6] > 0.5)    # 0 or 1
    right = int(obs[7] > 0.5)    # 0 or 1

    s = ix
    s = s * 5 + iy
    s = s * 5 + ivx
    s = s * 5 + ivy
    s = s * 5 + ia
    s = s * 3 + iva
    s = s * 2 + left
    s = s * 2 + right
    return int(s)


# Control grid
# largeur 0,05 pour x, 0,1 pour les autres variables, 5 cases chacune
edges_x_control = [-0.1, -0.05, 0.05, 0.1]
edges_y_control = [-0.2, -0.1, 0.1, 0.2]
edges_vx_control = [-0.2, -0.1, 0.1, 0.2]
edges_vy_control = [-0.2, -0.1, 0.1, 0.2]
edges_angle_control = [-0.2, -0.1, 0.1, 0.2]
edges_vangle_control = [-0.2, -0.1, 0.1, 0.2]

N_STATES_CONTROL = 5 * 5 * 5 * 5 * 5 * 5 * 4    # 62 500

def discretize_control(obs):
    ix  = np.digitize(obs[0], edges_x_control)
    iy  = np.digitize(obs[1], edges_y_control)
    ivx = np.digitize(obs[2], edges_vx_control)
    ivy = np.digitize(obs[3], edges_vy_control)
    ia  = np.digitize(obs[4], edges_angle_control)
    iva = np.digitize(obs[5], edges_vangle_control)
    left  = int(obs[6] > 0.5)
    right = int(obs[7] > 0.5)

    s = ix
    s = s * 5 + iy
    s = s * 5 + ivx
    s = s * 5 + ivy
    s = s * 5 + ia
    s = s * 5 + iva      
    s = s * 2 + left
    s = s * 2 + right
    return int(s)