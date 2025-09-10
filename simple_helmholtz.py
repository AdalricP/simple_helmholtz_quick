import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sympy as sp
from sympy import symbols, diff, simplify

# ============================================================================
# CHANGE YOUR VECTOR FIELD HERE:
# ============================================================================
x, y = symbols('x y')
Fx = x + y
Fy = -x + y
# ============================================================================

divergence = diff(Fx, x) + diff(Fy, y)
curl = diff(Fy, x) - diff(Fx, y)

phi = -(x**2 + y**2)/2
grad_phi_x = diff(phi, x)
grad_phi_y = diff(phi, y)

irrot_x = -grad_phi_x
irrot_y = -grad_phi_y

solen_x = Fx - irrot_x
solen_y = Fy - irrot_y

print("=" * 50)
print("SIMPLE HELMHOLTZ THEOREM")
print("=" * 50)
print(f"Original Field: F = ({Fx}, {Fy})")
print(f"Divergence: ∇·F = {divergence}")
print(f"Curl: ∇×F = {curl}")
print(f"Scalar Potential: φ = {phi}")
print(f"Irrotational part: -∇φ = ({irrot_x}, {irrot_y})")
print(f"Solenoidal part: ∇×A = ({solen_x}, {solen_y})")
print("=" * 50)

# Create the plot
fig, axes = plt.subplots(2, 2, figsize=(12, 10))
fig.suptitle('Simple Helmholtz Theorem: F = (x + y, -x + y)', fontsize=14, fontweight='bold')

# Grid
x_vals = np.linspace(-2, 2, 15)
y_vals = np.linspace(-2, 2, 15)
X, Y = np.meshgrid(x_vals, y_vals)

# Calculate field values
Fx_vals = X + Y
Fy_vals = -X + Y
irrot_x_vals = X
irrot_y_vals = Y
solen_x_vals = Y
solen_y_vals = -X

# Plot 1: Original Field
axes[0, 0].quiver(X, Y, Fx_vals, Fy_vals, color='blue', alpha=0.7, scale=20)
axes[0, 0].set_title('1. Original Field\nF = (x + y, -x + y)', fontweight='bold')
axes[0, 0].set_xlabel('x')
axes[0, 0].set_ylabel('y')
axes[0, 0].grid(True, alpha=0.3)
axes[0, 0].set_aspect('equal')

# Plot 2: Irrotational part (from divergence) -∇φ = (x, y)
axes[0, 1].quiver(X, Y, irrot_x_vals, irrot_y_vals, color='red', alpha=0.7, scale=20)
axes[0, 1].set_title('2. Irrotational Part\n-∇φ = (x, y)', fontweight='bold')
axes[0, 1].set_xlabel('x')
axes[0, 1].set_ylabel('y')
axes[0, 1].grid(True, alpha=0.3)
axes[0, 1].set_aspect('equal')

# Plot 3: Solenoidal part (from curl) ∇×A = (y, -x)
axes[1, 0].quiver(X, Y, solen_x_vals, solen_y_vals, color='green', alpha=0.7, scale=20)
axes[1, 0].set_title('3. Solenoidal Part\n∇×A = (y, -x)', fontweight='bold')
axes[1, 0].set_xlabel('x')
axes[1, 0].set_ylabel('y')
axes[1, 0].grid(True, alpha=0.3)
axes[1, 0].set_aspect('equal')

# Plot 4: Reconstruction (should be identical to original)
recon_x = irrot_x_vals + solen_x_vals
recon_y = irrot_y_vals + solen_y_vals
axes[1, 1].quiver(X, Y, recon_x, recon_y, color='purple', alpha=0.7, scale=20)
axes[1, 1].set_title('4. Reconstruction\nF = -∇φ + ∇×A', fontweight='bold')
axes[1, 1].set_xlabel('x')
axes[1, 1].set_ylabel('y')
axes[1, 1].grid(True, alpha=0.3)
axes[1, 1].set_aspect('equal')

plt.tight_layout()
plt.savefig('simple_helmholtz.png', dpi=300, bbox_inches='tight')
print("\nPlot saved as 'simple_helmholtz.png'")
print("Done! ✓")
