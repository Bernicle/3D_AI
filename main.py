import trimesh
import numpy as np
import os
from vedo import Mesh, show, settings # <--- New imports for rendering

def generate_and_export_house_obj(filename="simple_house.obj"):
    """
    Generates a simple 3D house model (cube + pyramid roof)
    and exports it as a Wavefront OBJ file using Trimesh.
    (Function remains unchanged from your original script)
    """
    
    # --- 1. Define Geometry for the HOUSE BODY (Cube) ---
    body_vertices = np.array([
        [-1, -1, 0], [ 1, -1, 0], [ 1,  1, 0], [-1,  1, 0],
        [-1, -1, 2], [ 1, -1, 2], [ 1,  1, 2], [-1,  1, 2]
    ])
    body_faces = np.array([
        [0, 1, 2], [0, 2, 3], 
        [4, 5, 6], [4, 6, 7], 
        [0, 1, 5], [0, 5, 4], 
        [1, 2, 6], [1, 6, 5], 
        [2, 3, 7], [2, 7, 6], 
        [3, 0, 4], [3, 4, 7]
    ])
    body_mesh = trimesh.Trimesh(vertices=body_vertices, faces=body_faces)

    # --- 2. Define Geometry for the ROOF (Pyramid) ---
    roof_vertices = np.array([
        [-1, -1, 2], [ 1, -1, 2], [ 1,  1, 2], [-1,  1, 2], 
        [ 0,  0, 3.5]
    ])
    roof_faces = np.array([
        [0, 4, 1], 
        [1, 4, 2], 
        [2, 4, 3], 
        [3, 4, 0]
    ])
    roof_mesh = trimesh.Trimesh(vertices=roof_vertices, faces=roof_faces)
    
    # --- 3. Combine and Export ---
    house_mesh = trimesh.util.concatenate([body_mesh, roof_mesh])
    house_mesh.export(filename)
    
    print(f"✅ House model generated and saved to: {os.path.abspath(filename)}")
    return filename

# --- Main execution block ---
obj_file = generate_and_export_house_obj()
