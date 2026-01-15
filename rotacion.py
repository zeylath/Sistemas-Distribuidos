import numpy as np

def rot_x(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota un punto 3D alrededor del eje X.

    Parameters:
        x (float): coordenada X.
        y (float): coordenada Y.
        z (float): coordenada Z.
        theta (float): ángulo en radianes.

    Returns:
        np.ndarray: vector rotado (shape (3,)).
    """
    R = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta),  np.cos(theta)],
    ])
    p = np.array([x, y, z], dtype=float)
    return R @ p


def rot_y(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota un punto 3D alrededor del eje Y.

    Parameters:
        x (float): coordenada X.
        y (float): coordenada Y.
        z (float): coordenada Z.
        theta (float): ángulo en radianes.

    Returns:
        np.ndarray: vector rotado (shape (3,)).
    """
    R = np.array([
        [ np.cos(theta), 0, np.sin(theta)],
        [ 0,             1, 0],
        [-np.sin(theta), 0, np.cos(theta)],
    ])
    p = np.array([x, y, z], dtype=float)
    return R @ p


def rot_z(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota un punto 3D alrededor del eje Z.

    Parameters:
        x (float): coordenada X.
        y (float): coordenada Y.
        z (float): coordenada Z.
        theta (float): ángulo en radianes.

    Returns:
        np.ndarray: vector rotado (shape (3,)).
    """
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0,              0,             1],
    ])
    p = np.array([x, y, z], dtype=float)
    return R @ p


def rotar(x: float, y: float, z: float, theta: float, axis: str) -> np.ndarray:
    """
    Rota un punto 3D respecto al eje especificado.

    Parameters:
        x (float): coordenada X.
        y (float): coordenada Y.
        z (float): coordenada Z.
        theta (float): ángulo en radianes.
        axis (str): eje de rotación; 'x', 'y' o 'z' (insensible a mayúsculas).

    Returns:
        np.ndarray: vector rotado (shape (3,)).
    """
    a = axis.lower()
    if a == 'x':
        return rot_x(x, y, z, theta)
    if a == 'y':
        return rot_y(x, y, z, theta)
    if a == 'z':
        return rot_z(x, y, z, theta)
    raise ValueError("axis debe ser 'x', 'y' o 'z'")
