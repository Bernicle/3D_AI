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

# --- Rendering the OBJ file with VEDO ---

def render_obj_file_vedo(filename):
    """
    Loads an OBJ file and renders it for viewing using the Vedo library.
    """
    try:
        # Optional: Set a plain white background for better visibility
        settings.background = 'white'
        
        # 1. Load the OBJ file directly using Vedo's Mesh class
        house_mesh = Mesh(filename)
        
        # 2. Apply styling (optional)
        # We can color the mesh (e.g., brown) and add edges for clarity
        house_mesh.c("brown").lineWidth(1).wireframe(False)
        
        print("\n⏳ Rendering the 3D model with Vedo... (A new interactive window should open)")
        
        # 3. Display the mesh in an interactive window with axes
        # show() handles setting up the renderer, camera, and window.
        show(
            house_mesh, 
            "Simple Procedural House Model (Vedo)", 
            axes=1, # Show an XYZ axis marker
            viewup='z' # Ensure Z is pointing up
        ).close()
        
    except FileNotFoundError:
        print(f"\n❌ Error: OBJ file not found at {filename}")
    except ImportError:
        print("\n❌ Error: Vedo or its dependencies are not correctly installed.")
        print("Please run: pip install vedo")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred during Vedo rendering: {e}")


# Render the file we just created
render_obj_file_vedo(obj_file)