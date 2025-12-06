"""
CE361 Course Project: Multi-Layer Elastic Pavement Analysis
Project Template with TODOs

This template provides the structure for implementing a pavement analysis tool
based on Burmister's Layered Elastic Theory. Complete all TODO sections.

Team Members:
- Student 1: [Name] - Part 1: Coordinate System
- Student 2: [Name] - Part 2: Bessel Function Zeros  
- Student 3: [Name] - Part 5: Strain Calculation & Visualization
- Group Work: Part 3: Matrix Calculator

Date: [Semester Year]
"""

# ============================================================================
# Part 0: Setup and Imports (PROVIDED)
# ============================================================================

import numpy as np
from numpy import cumsum, append, insert, pi, inf, sqrt, sort, zeros, ones, diff, delete, array, arange, linspace
from numpy import exp, repeat, squeeze, gradient, meshgrid
from numpy import sum as arrsum

from scipy.special import jv  # Bessel function
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve

# Optional: Import your own plotting module or use matplotlib directly
from MatLEA_Sub02_Plot_Contour import Plot_Contour

import matplotlib.pyplot as plt
from matplotlib import cm
import seaborn as sns

sns.set_style('whitegrid')

print("✓ All libraries imported successfully!")


# ============================================================================
# Part 1: Coordinate System and Layer Identification
# 👤 STUDENT 1 ASSIGNMENT
# ============================================================================

def Modify_coordinates(ZCoord, Thick):
    """
    Preprocess Z-coordinates to determine layer information.
    
    Parameters:
    -----------
    ZCoord : array
        Depths below surface (absolute coordinates)
    Thick : array
        Layer thicknesses [h1, h2, h3, ...]
    
    Returns:
    --------
    list of three arrays:
        [0] : Absolute Z coordinates (same as input)
        [1] : Relative Z coordinates within each layer
        [2] : Layer number for each point (1-indexed)
    
    Example:
    --------
    If layers are [4, 6, 8] inches thick:
    - Z = 0 → Layer 1, relative z = 0
    - Z = 5 → Layer 2, relative z = 1 (5-4)
    - Z = 12 → Layer 3, relative z = 2 (12-10)
    """
    
    # TODO 1.1: Create cumulative layer depths
    # Hint: Use insert, append, cumsum to create [0, 4, 10, 18, inf] from [4, 6, 8]
    Thick = None  #TODO: Complete here using 
    
    # TODO 1.2: Initialize output arrays
    data_no = len(ZCoord)
    ZCoord = None  #TODO: Complete here
    #         The list should contain: [absolute coords, relative coords, layer numbers]
    
    # TODO 1.3: Loop through each point and determine its layer
    for i in range(data_no):
        for j in range(1, len(Thick)):
            # TODO 1.4: Check if point is within this layer by comparing ZCoord[0][i] with Thick[j]
            if None:  #TODO: Complete here
                # TODO 1.5: Calculate relative coordinate (depth from top of layer)
                ZCoord[1][i] = None  #TODO: Complete here
                
                # TODO 1.6: Assign layer number (1-indexed)
                ZCoord[2][i] = None  #TODO: Complete here using j
                break
    
    return ZCoord


# Test the function (PROVIDED)
def test_modify_coordinates():
    """Test coordinate modification function"""
    test_z = array([0, 2, 4, 6, 12, 20])
    test_h = array([4, 6, 8])
    
    result = Modify_coordinates(test_z, test_h)
    
    print("=" * 60)
    print("Testing Modify_coordinates Function")
    print("=" * 60)
    print(f"Layer thicknesses: {test_h}")
    print(f"Cumulative depths: 0, 4, 10, 18")
    print(f"\nAbsolute Z: {result[0]}")
    print(f"Relative Z: {result[1]}")
    print(f"Layer #:    {result[2]}")
    print("\nInterpretation:")
    for i, z in enumerate(test_z):
        print(f"  z={z:4.1f} → Layer {result[2][i]}, relative depth {result[1][i]:.1f}")


# Visualization function (PROVIDED)
def plot_pavement_structure(h_layer, E, labels=None):
    """Visualize the pavement layer structure."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
    
    # Plot 1: Layer thickness
    depths = np.insert(np.cumsum(h_layer), 0, 0)
    colors = plt.cm.terrain(np.linspace(0.3, 0.8, len(h_layer) + 1))
    
    if labels is None:
        labels = [f'Layer {i + 1}' for i in range(len(h_layer))] + ['Subgrade']
    
    for i in range(len(depths) - 1):
        ax1.fill_between([0, 10], depths[i], depths[i + 1],
                         color=colors[i], alpha=0.7, edgecolor='black', linewidth=2)
        mid_depth = (depths[i] + depths[i + 1]) / 2
        ax1.text(5, mid_depth, labels[i], ha='center', va='center', fontsize=12, weight='bold')
    
    # Subgrade
    ax1.fill_between([0, 10], depths[-1], depths[-1] + 10,
                     color=colors[-1], alpha=0.7, edgecolor='black', linewidth=2)
    ax1.text(5, depths[-1] + 5, labels[-1], ha='center', va='center', fontsize=12, weight='bold')
    
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, depths[-1] + 10)
    ax1.invert_yaxis()
    ax1.set_xlabel('Width (arbitrary)', fontsize=12)
    ax1.set_ylabel('Depth (in)', fontsize=12)
    ax1.set_title('Pavement Structure', fontsize=14, weight='bold')
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Stiffness profile
    E_all = np.append(E, E[-1])  # Include subgrade
    for i in range(len(depths) - 1):
        ax2.fill_betweenx([depths[i], depths[i + 1]], 0, E_all[i] / 1000,
                          color=colors[i], alpha=0.7, edgecolor='black', linewidth=2)
    
    ax2.fill_betweenx([depths[-1], depths[-1] + 10], 0, E_all[-1] / 1000,
                      color=colors[-1], alpha=0.7, edgecolor='black', linewidth=2)
    
    ax2.set_ylim(0, depths[-1] + 10)
    ax2.invert_yaxis()
    ax2.set_xlabel('Elastic Modulus (ksi)', fontsize=12)
    ax2.set_ylabel('Depth (in)', fontsize=12)
    ax2.set_title('Stiffness Profile', fontsize=14, weight='bold')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('pavement_structure.png', dpi=150, bbox_inches='tight')
    print("✓ Pavement structure visualization saved!")


# ============================================================================
# Part 2: Numerical Methods - Bessel Function Zeros
# 👤 STUDENT 2 ASSIGNMENT
# ============================================================================

def halley(n, x0, kind=1):
    """
    Find root of nth order Bessel function using Halley's method.
    
    Halley's method is a root-finding algorithm with cubic convergence,
    faster than Newton's method (quadratic convergence).
    
    Theory:
    -------
    For finding zeros of J_n(x):
    - J_n(x) = 0 is what we want to solve
    - J'_n(x) ≈ -J_(n+1)(x) for derivative
    - Halley's formula: x_new = x_old - 2*f*f' / (2*(f')² - f*f'')
    
    Parameters:
    -----------
    n : int
        Order of Bessel function
    x0 : float
        Initial guess
    kind : int
        Type of Bessel function (1 for J_n)
    
    Returns:
    --------
    float : Root of Bessel function (or inf if failed)
    """
    
    tol = 1e-12      # Convergence tolerance
    maxiter = 100    # Maximum iterations
    
    # TODO 2.1: Initialize error and counter
    err = None       #TODO: Complete here using value 1 (must be non-zero to enter loop)
    counter = None   #TODO: Complete here using value 0 (iteration counter)
    
    # TODO 2.2: Implement Halley's method iteration
    while (abs(err) > tol) and (counter < maxiter):
        # Calculate Bessel function values
        a = jv(n, x0)          # J_n(x0)
        
        # TODO 2.3: Calculate J_(n+1)(x0) for the derivative approximation
        b = None               #TODO: Complete here
        
        # Calculate error using Halley's formula
        # Formula: err = 2*a*x0*(n*a - b*x0) / denominator
        denominator = 2 * (b ** 2) * (x0 ** 2) - a * b * x0 * (4 * n + 1) + (n * (n + 1) + x0 ** 2) * (a ** 2)
        
        # TODO 2.4: Complete the numerator and calculate error
        numerator = None       #TODO: Complete here
        err = None             #TODO: Complete here
        
        # TODO 2.5: Update x0 using the calculated error
        x0 = None              #TODO: Complete here
        counter += 1
    
    # Check convergence
    if counter > maxiter - 1:
        return inf  # Failed to converge
    
    return x0


def besselzero(n, k, kind=1):
    """
    Find first k positive zeros of nth order Bessel function.
    
    Uses Halley's method with systematic initial guesses.
    
    Parameters:
    -----------
    n : int
        Order of Bessel function
    k : int
        Number of zeros to find
    kind : int
        Type of Bessel function
    
    Returns:
    --------
    array : First k positive zeros
    """
    
    k3 = 3 * k  # Find extra zeros then filter duplicates
    x = zeros(k3)
    
    # TODO 2.6: Loop through and find zeros
    for i in range(k3):
        # Initial guess (improves with each i)
        x0 = 1 + sqrt(2) + i * pi + n + n ** 0.4
        
        # TODO 2.7: Call halley function to find the zero
        x[i] = None            #TODO: Complete here

        if x[i] == inf:
            print(f'Bad guess at i={i}!')
    
    # Sort and remove duplicates
    x = sort(x)
    dx = insert(diff(x), 0, 1)
    counter = 0
    while counter < k:
        if dx[counter] < 1e-8:  # Too close, probably duplicate
            dx = delete(dx, counter)
            x = delete(x, counter)
        else:
            counter += 1
    
    return x[:k]


# Test Bessel zero finding (PROVIDED)
def test_bessel_zeros():
    """Test Bessel zero finding function"""
    print("\n" + "=" * 60)
    print("Testing Bessel Zero Finding")
    print("=" * 60)
    
    zeros = besselzero(0, 5, 1)
    print("First 5 zeros of J_0(x):")
    print(zeros)
    print("\nExpected (approximately):")
    print("[2.4048, 5.5201, 8.6537, 11.7915, 14.9309]")
    
    print("\nVerification (should be near zero):")
    for z in zeros:
        print(f"J_0({z:.4f}) = {jv(0, z):.2e}")


def create_integration_parameters(k_zeros, CR):
    """
    Create non-uniform integration parameter array.
    
    Dense near m=0, sparser at larger m values for efficient integration.
    This creates a non-uniform grid optimized for Hankel transform integration.
    
    Parameters:
    -----------
    k_zeros : array
        Bessel function zeros
    CR : float
        Contact radius for normalization
    
    Returns:
    --------
    array : Integration parameters (m values)
    """
    # Normalize zeros by contact radius
    ms_zeros = zeros(len(k_zeros) + 1)
    ms_zeros[1:] = k_zeros / (CR * 3)
    len_ms_zeros = len(ms_zeros)
    
    # Define density: [20, 15, 10, 10] points between consecutive zeros
    n1 = array([20, 15, 10, 10])
    nc = cumsum(n1)
    
    # Calculate total array length
    len_ms = (arrsum(n1[0:3]) - 2) + (len_ms_zeros - 4) * (n1[-1] - 1)
    ms = zeros(len_ms)
    
    # TODO 2.8: Fill in the array with linspace between zeros
    # First interval: 20 points between ms_zeros[0] and ms_zeros[1]
    ms[0:nc[0]] = linspace(ms_zeros[0], ms_zeros[1], num=n1[0])
    
    # TODO 2.9: Second interval: 15 points between ms_zeros[1] and ms_zeros[2]
    ms[nc[0]-1:nc[1]-1] = None  #TODO: Complete here
    
    # TODO 2.10: Third interval: 10 points between ms_zeros[2] and ms_zeros[3]
    ms[nc[1]-1:nc[2]-1] = None  #TODO: Complete here
    
    # Remaining intervals: 10 points each
    for i in range(4, len_ms_zeros):
        istart = nc[2] - 3 + (i - 4) * (n1[3] - 1)
        iend = nc[2] - 2 + (i - 3) * (n1[3] - 1)
        ms[istart:iend] = linspace(ms_zeros[i-1], ms_zeros[i], num=n1[3])
    
    # Remove the first element (m=0 causes singularity)
    ms = delete(ms, 0)
    
    return ms


# ============================================================================
# Part 3: Matrix Calculator
# 👥 GROUP WORK - ALL STUDENTS COLLABORATE
# ============================================================================

def mat_calculator(m, E, PR, h_layer):
    """
    Construct the coefficient matrix M for layered elastic analysis.
    
    This creates the 3D matrix M[4n-2 × 4n-2 × len(m)] where n is number of layers.
    Each layer interface contributes 4 equations for continuity conditions.
    
    Theory:
    -------
    At each interface, we enforce:
    1. Vertical displacement continuity
    2. Vertical stress continuity
    3. Horizontal displacement continuity
    4. Shear stress continuity
    
    Each layer has 4 integration constants (A, B, C, D) in the solution.
    
    Parameters:
    -----------
    m : array
        Integration parameters
    E : array
        Elastic moduli for each layer
    PR : array
        Poisson's ratios for each layer
    h_layer : array
        Layer thicknesses
    
    Returns:
    --------
    3D array : Coefficient matrix M
    """
    
    num_m = len(m)
    n_layer = len(PR)
    M = zeros((4*n_layer - 2, 4*n_layer - 2, num_m))
    
    # ==========================================
    # First Layer (PROVIDED)
    # Surface boundary conditions
    # ==========================================
    nu = PR[0] * ones(num_m)
    M[0][0] = m
    M[0][1] = m
    M[0][2] = -1 + 2*nu
    M[0][3] = 1 - 2*nu
    
    M[1][0] = m
    M[1][1] = -m
    M[1][2] = 2*nu
    M[1][3] = 2*nu
    
    # ==========================================
    # Intermediate Layers
    # TODO 3.1-3.6: Complete interface equations
    # ==========================================
    for i in range(1, n_layer-1):
        hi = h_layer[i-1]
        expmhi = exp(hi * m)
        
        # Material properties at interface
        nuit = ones(num_m) * PR[i-1]  # Top layer Poisson's ratio
        nuib = ones(num_m) * PR[i]    # Bottom layer Poisson's ratio
        Eit = E[i-1]                   # Top layer modulus
        Eib = E[i]                     # Bottom layer modulus
        alphai = ((1 + nuib) * Eit) / ((1 + nuit) * Eib)
        
        # Row 4*(i-1)+2: Vertical displacement continuity
        M[4*(i-1)+2][4*(i-1)+0] = m * expmhi
        
        # TODO 3.1: Complete the remaining terms for vertical displacement continuity
        M[4*(i-1)+2][4*(i-1)+1] = m/expmhi  #TODO: Complete here
        M[4*(i-1)+2][4*(i-1)+2] = (-1+hi*m+2*nuit)*expmhi  #TODO: Complete here
        M[4*(i-1)+2][4*(i-1)+3] = (-1+hi*m+2*nuit)/expmhi #TODO: Complete here
        
        M[4*(i-1)+2][4*(i-1)+4] = -m
        M[4*(i-1)+2][4*(i-1)+5] = -m
        M[4*(i-1)+2][4*(i-1)+6] = 1 - 2*nuib
        M[4*(i-1)+2][4*(i-1)+7] = -1 + 2*nuib
        
        # Row 4*(i-1)+3: Vertical stress continuity
        M[4*(i-1)+3][4*(i-1)+0] = m * expmhi
        M[4*(i-1)+3][4*(i-1)+1] = -m / expmhi
        
        # TODO 3.2: Complete the vertical stress continuity terms
        M[4*(i-1)+3][4*(i-1)+2] = (-2 + hi*m + 4*nuit) * expmhi  #TODO: Complete here
        M[4*(i-1)+3][4*(i-1)+3] = (-2 - hi*m + 4*nuit) / expmhi  #TODO: Complete here
        
        M[4*(i-1)+3][4*(i-1)+4] = -alphai * m
        M[4*(i-1)+3][4*(i-1)+5] = alphai * m
        M[4*(i-1)+3][4*(i-1)+6] = (2 - 4*nuib) * alphai
        M[4*(i-1)+3][4*(i-1)+7] = (2 - 4*nuib) * alphai
        
        # TODO 3.3: Row 4*(i-1)+4: Horizontal displacement continuity
        M[4*(i-1)+4][4*(i-1)+0] = None  #TODO: Complete here
        M[4*(i-1)+4][4*(i-1)+1] = None  #TODO: Complete here
        M[4*(i-1)+4][4*(i-1)+2] = None  #TODO: Complete here
        M[4*(i-1)+4][4*(i-1)+3] = None  #TODO: Complete here
        M[4*(i-1)+4][4*(i-1)+4] = None  #TODO: Complete here
        M[4*(i-1)+4][4*(i-1)+5] = None  #TODO: Complete here
        M[4*(i-1)+4][4*(i-1)+6] = None  #TODO: Complete here
        M[4*(i-1)+4][4*(i-1)+7] = None  #TODO: Complete here
        
        # TODO 3.4: Row 4*(i-1)+5: Shear stress continuity
        M[4*(i-1)+5][4*(i-1)+0] = None  #TODO: Complete here
        M[4*(i-1)+5][4*(i-1)+1] = None  #TODO: Complete here
        M[4*(i-1)+5][4*(i-1)+2] = None  #TODO: Complete here
        M[4*(i-1)+5][4*(i-1)+3] = None  #TODO: Complete here
        M[4*(i-1)+5][4*(i-1)+4] = None  #TODO: Complete here
        M[4*(i-1)+5][4*(i-1)+5] = None  #TODO: Complete here
        M[4*(i-1)+5][4*(i-1)+6] = None  #TODO: Complete here
        M[4*(i-1)+5][4*(i-1)+7] = None  #TODO: Complete here
    
    # ==========================================
    # Subgrade Layer (PROVIDED - Special Case)
    # Bottom boundary conditions
    # ==========================================
    i = n_layer - 1
    hi = h_layer[i-1]
    expmhi = exp(hi * m)
    
    nuit = ones(num_m) * PR[i-1]
    nuib = ones(num_m) * PR[i]
    Eit = E[i-1]
    Eib = E[i]
    alphai = ((1 + nuib) * Eit) / ((1 + nuit) * Eib)
    
    M[4*(i-1)+2][4*(i-1)+0] = m * expmhi
    M[4*(i-1)+2][4*(i-1)+1] = m / expmhi
    M[4*(i-1)+2][4*(i-1)+2] = (-1 + hi*m + 2*nuit) * expmhi
    M[4*(i-1)+2][4*(i-1)+3] = (1 + hi*m - 2*nuit) / expmhi
    M[4*(i-1)+2][4*(i-1)+4] = -m
    M[4*(i-1)+2][4*(i-1)+5] = -1 + 2*nuib
    
    M[4*(i-1)+3][4*(i-1)+0] = m * expmhi
    M[4*(i-1)+3][4*(i-1)+1] = -m / expmhi
    M[4*(i-1)+3][4*(i-1)+2] = (-2 + hi*m + 4*nuit) * expmhi
    M[4*(i-1)+3][4*(i-1)+3] = (-2 - hi*m + 4*nuit) / expmhi
    M[4*(i-1)+3][4*(i-1)+4] = alphai * m
    M[4*(i-1)+3][4*(i-1)+5] = alphai * (2 - 4*nuib)
    
    M[4*(i-1)+4][4*(i-1)+0] = m * expmhi
    M[4*(i-1)+4][4*(i-1)+1] = -m / expmhi
    M[4*(i-1)+4][4*(i-1)+2] = (hi*m + 2*nuit) * expmhi
    M[4*(i-1)+4][4*(i-1)+3] = (-hi*m + 2*nuit) / expmhi
    M[4*(i-1)+4][4*(i-1)+4] = m
    M[4*(i-1)+4][4*(i-1)+5] = -2*nuib
    
    M[4*(i-1)+5][4*(i-1)+0] = m * expmhi
    M[4*(i-1)+5][4*(i-1)+1] = m / expmhi
    M[4*(i-1)+5][4*(i-1)+2] = (1 + hi*m) * expmhi
    M[4*(i-1)+5][4*(i-1)+3] = (-1 + hi*m) / expmhi
    M[4*(i-1)+5][4*(i-1)+4] = -alphai * m
    M[4*(i-1)+5][4*(i-1)+5] = alphai
    
    return M


# ============================================================================
# Part 4: Sparse Linear Solver (PROVIDED)
# ============================================================================

def solvelinsys3(M, Y):
    """
    Solve multiple linear systems: M(:,:,k) * X(:,k) = Y(:,k) for all k
    
    Uses sparse matrix representation for efficiency.
    This is an advanced function - PROVIDED complete.
    
    Parameters:
    -----------
    M : 3D array (m × n × p)
        Coefficient matrices
    Y : 2D or 3D array
        Right-hand side vectors
    
    Returns:
    --------
    X : Solution array
    """
    m, n, p = M.shape
    
    # Handle Y dimensions
    if Y.shape[0] != m:
        raise ValueError('M and Y incompatible in first dimension')
    if Y.shape[1] != p:
        if Y.ndim == 2:
            Y = Y.reshape((m, 1, -1))
        elif Y.shape[1] != 1:
            raise ValueError('M and Y incompatible in second dimension')
        Y = repeat(Y, p, axis=1)
    
    Y = Y.transpose().reshape((m*p, -1))
    q = Y.shape[1]
    
    # Build sparse matrix
    row = repeat(arange(m*p).reshape(-1,m), n, axis=0).reshape(-1,1)
    col = repeat(arange(n*p).reshape(-1,1), m, axis=1).reshape(-1,1)
    M = M.transpose().reshape(m*n*p, -1)
    M = coo_matrix((M[:,0], (row[:,0], col[:,0])))
    
    # Solve
    X = spsolve(M, Y).reshape([p,n,q]).transpose()
    
    if p == 1:
        X = X.reshape([n, q])
    
    return X


# ============================================================================
# Part 5: Post-Processing and Strain Calculation
# 👤 STUDENT 3 ASSIGNMENT
# ============================================================================

def calculate_strains(Sig_z, Sig_r, Sig_t, Tau_rz, E_layer, nu_layer, layer_nums):
    """
    Calculate strain components from stress using Hooke's law.
    
    Theory: Generalized Hooke's Law for 3D stress state
    -------
    For isotropic linear elastic materials:
    ε_z = (1/E)[σ_z - ν(σ_r + σ_t)]
    ε_r = (1/E)[σ_r - ν(σ_z + σ_t)]
    ε_t = (1/E)[σ_t - ν(σ_z + σ_r)]
    γ_rz = τ_rz / G,  where G = E/[2(1+ν)]
    
    Parameters:
    -----------
    Sig_z, Sig_r, Sig_t, Tau_rz : arrays
        Stress components at each point (2D arrays)
    E_layer : array
        Elastic modulus of each layer
    nu_layer : array
        Poisson's ratio of each layer
    layer_nums : array
        Layer number for each point (1-indexed)
    
    Returns:
    --------
    Eps_z, Eps_r, Eps_t, Eps_rz : arrays
        Strain components (same shape as input)
    """
    
    # Get properties for each point based on layer
    E_i = array([E_layer[i-1] for i in layer_nums])
    nu_i = array([nu_layer[i-1] for i in layer_nums])
    
    # TODO 5.1: Calculate shear modulus
    G_i = E_i/(2*(1+nu_i))  #TODO: Complete here
    # Reshape to match 2D stress arrays for broadcasting
    E_i = E_i.reshape(-1, 1)
    nu_i = nu_i.reshape(-1, 1)
    G_i = G_i.reshape(-1, 1)
    
    # TODO 5.2: Calculate vertical strain
    Eps_z = (1/E_i)*(Sig_z-nu_i*(Sig_r+Sig_t))  #TODO: Complete here
    
    # TODO 5.3: Calculate radial strain
    Eps_r = (1/E_i)*(Sig_r-nu_i*(Sig_z+Sig_t)) #TODO: Complete here
    
    # TODO 5.4: Calculate tangential strain
    Eps_t = (1/E_i)*(Sig_t-nu_i*(Sig_z+Sig_r))  #TODO: Complete here
    
    # TODO 5.5: Calculate shear strain
    Eps_rz = Tau_rz/G_i  #TODO: Complete here
    
    return Eps_z, Eps_r, Eps_t, Eps_rz


# ============================================================================
# Part 6: Visualization
# 👤 STUDENT 3 + GROUP ASSIGNMENT
# ============================================================================

def plot_contours(output, response_type='stress_z'):
    """
    Create contour plots of pavement responses.
    
    Parameters:
    -----------
    output : dict
        Results dictionary from MatLEA
    response_type : str
        Which response to plot (stress_z, strain_z, disp_z, etc.)
    """
    
    # Extract data from output dictionary
    r = output['r']
    z = output['z']
    response = output[response_type]
    h_layer = output['thick']
    
    # Create grid for contour plot
    r_unique = np.unique(r)
    z_unique = np.unique(z)
    R, Z = np.meshgrid(r_unique, z_unique)
    
    # Reshape response to 2D
    Response = response.reshape(len(z_unique), len(r_unique))
    
    # Create the plot
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # TODO 6.1: Create contour levels
    # Hint: Use np.linspace from min to max of Response
    levels = np.linspace(Response.min(),Response.max(),20)  #TODO: Complete here using np.linspace(Response.min(), Response.max(), 20)
    
    contour = ax.contourf(R, Z, Response, levels=levels, cmap='RdYlBu_r')
    
    # Add colorbar
    cbar = plt.colorbar(contour, ax=ax)
    
    # TODO 6.2: Set appropriate colorbar label based on response_type
    label_dict = {
        'stress_z': 'Vertical Stress (psi)',
        'stress_r': 'Radial Stress (psi)',
        'stress_t': 'Tangential Stress (psi)',
        'stress_rz': 'Shear Stress (psi)',
        'strain_z': 'Vertical Strain',
        'strain_r': 'Radial Strain',
        'strain_t': 'Tangential Strain',
        'strain_rz': 'Shear Strain',
        'disp_z': 'Vertical Displacement (in)',
        'disp_r': 'Horizontal Displacement (in)'
    }
    cbar_label = label_dict.get(response_type, response)  #TODO: Complete here using label_dict.get(response_type, response_type)
    cbar.set_label(cbar_label, fontsize=12)
    
    # Add layer boundaries
    depths = np.cumsum(np.insert(h_layer, 0, 0))
    for depth in depths[1:]:
        ax.axhline(y=depth, color='black', linestyle='--', linewidth=2, alpha=0.7)
    
    # Labels and formatting
    ax.set_xlabel('Radial Distance (in)', fontsize=12)
    ax.set_ylabel('Depth (in)', fontsize=12)
    
    # TODO 6.3: Set appropriate title based on response_type
    title_dict = {
        'stress_z': 'Vertical Stress Distribution',
        'stress_r': 'Radial Stress Distribution',
        'stress_t': 'Tangential Stress Distribution',
        'stress_rz': 'Shear Stress Distribution',
        'strain_z': 'Vertical Strain Distribution',
        'strain_r': 'Radial Strain Distribution',
        'strain_t': 'Tangential Strain Distribution',
        'strain_rz': 'Shear Strain Distribution',
        'disp_z': 'Vertical Displacement Distribution',
        'disp_r': 'Horizontal Displacement Distribution'
    }
    title = title_dict.get(response_type,response_type)  #TODO: Complete here using title_dict.get(response_type, response_type)
    ax.set_title(title, fontsize=14, weight='bold')
    
    ax.invert_yaxis()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    filename = f'{response_type}_contour.png'
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    print(f"✓ Saved: {filename}")
    plt.close()


# ============================================================================
# Part 7: Main Analysis Function
# This integrates all components - Study carefully!
# ============================================================================

def MatLEA_complete(ZCoord, RCoord, CP, CR, E, PR, h_layer):
    """
    Main layered elastic analysis function.
    
    This function orchestrates the complete analysis by:
    1. Computing Bessel function zeros
    2. Creating integration parameters
    3. Building coefficient matrix
    4. Solving for integration constants
    5. Computing Hankel transforms
    6. Performing inverse transforms
    7. Calculating all responses
    
    Parameters:
    -----------
    ZCoord : list of arrays
        Z-coordinates (absolute, relative, layer numbers)
    RCoord : array
        Radial coordinates
    CP : float
        Contact pressure
    CR : float
        Contact radius
    E : array
        Layer elastic moduli
    PR : array
        Layer Poisson's ratios
    h_layer : array
        Layer thicknesses
    
    Returns:
    --------
    dict : Complete results including stresses, strains, displacements
    """
    from time import time
    start_time = time()
    
    len_ZC = len(ZCoord[0])
    len_RC = len(RCoord)
    n_layer = len(E)
    
    print("Step 1: Computing Bessel zeros...")
    k = besselzero(0, 50, 1)
    ms_zeros = zeros(len(k)+1)
    ms_zeros[1:] = k / (CR * 3)
    len_ms_zeros = len(ms_zeros)
    
    print("Step 2: Creating integration parameters...")
    ms = create_integration_parameters(k, CR)
    len_ms = len(ms)
    
    print("Step 3: Building coefficient matrix...")
    M = mat_calculator(ms, E, PR, h_layer)
    
    print("Step 4: Creating loading vector...")
    Y = zeros([4 * n_layer - 2, len_ms])
    Y[0] = CP * CR * jv(1, ms * CR) / (ms ** 2)
    
    print("Step 5: Solving linear systems...")
    X = solvelinsys3(M, Y)
    
    print("Step 6: Extracting A, B, C, D constants...")
    ABCD = X[:,0:-2,:].reshape([4, n_layer - 1, len_ms], order='F')
    temporary = zeros([4, n_layer, len_ms])
    temporary[:,:-1,:] = ABCD
    ABCD = temporary.copy()
    
    ABCD[1, n_layer - 1, :] = X[0, -2, :]
    ABCD[3, n_layer - 1, :] = X[0, -1, :]
    
    A = squeeze(ABCD[0, :, :])
    B = squeeze(ABCD[1, :, :])
    C = squeeze(ABCD[2, :, :])
    D = squeeze(ABCD[3, :, :])
    
    Ai = array([A[i-1, :] for i in ZCoord[2]])
    Bi = array([B[i-1, :] for i in ZCoord[2]])
    Ci = array([C[i-1, :] for i in ZCoord[2]])
    Di = array([D[i-1, :] for i in ZCoord[2]])
    
    print("Step 7: Computing Hankel transforms...")
    nui = array([ones([len_ms]) * PR[i-1] for i in ZCoord[2]])
    mxzi = (ms.reshape(-1, 1) @ array(ZCoord[1]).reshape(1, -1)).transpose()
    mxZ = (ms.reshape(-1, 1) @ ones([len_ZC]).reshape(1, -1)).transpose()
    emxzi = exp(mxzi)
    
    # Hankel transforms (frequency domain)
    fi_sz = (Ai * mxZ * emxzi + Bi * mxZ / emxzi - 
             Ci * (1 - 2*nui - mxzi) * emxzi + Di * (1 - 2*nui + mxzi) / emxzi)
    
    fi_sr1 = (Ai * mxZ * emxzi + Bi * mxZ / emxzi + 
              Ci * (1 + 2*nui + mxzi) * emxzi - Di * (1 + 2*nui - mxzi) / emxzi)
    fi_sr2 = (Ai * mxZ * emxzi + Bi * mxZ / emxzi + 
              Ci * (1 + mxzi) * emxzi - Di * (1 - mxzi) / emxzi)
    
    fi_st1 = (2 * Ci * nui * emxzi - 2 * Di * nui / emxzi)
    fi_st2 = (Ai * mxZ * emxzi + Bi * mxZ / emxzi + 
              Ci * (1 + mxzi) * emxzi - Di * (1 - mxzi) / emxzi)
    
    fi_srz = (Ai * mxZ * emxzi - Bi * mxZ / emxzi + 
              Ci * (2*nui + mxzi) * emxzi + Di * (2*nui - mxzi) / emxzi)
    
    fi_w = (-Ai * mxZ * emxzi + Bi * mxZ / emxzi + 
            Ci * (2 - 4*nui - mxzi) * emxzi + Di * (2 - 4*nui + mxzi) / emxzi)
    
    fi_u = (Ai * mxZ * emxzi + Bi * mxZ / emxzi + 
            Ci * (1 + mxzi) * emxzi - Di * (1 - mxzi) / emxzi)
    
    print("Step 8: Computing inverse Hankel transforms...")
    Sig_z = zeros([len_ZC, len_RC])
    Sig_r = Sig_z.copy()
    Sig_t = Sig_z.copy()
    Tau_rz = Sig_z.copy()
    Disp_z = Sig_z.copy()
    Disp_r = Sig_z.copy()
    
    dmxZ = gradient(mxZ)[1]
    Ei = array([E[i-1] for i in ZCoord[2]])
    nui = array([PR[i-1] for i in ZCoord[2]])
    
    # Inverse Hankel transform (back to spatial domain)
    for i in range(len_RC):
        RCoordi = RCoord[i]
        if RCoordi == 0:
            RCoordi = 1e-6  # Avoid singularity
        
        J0 = jv(0, mxZ * RCoordi)
        J1 = jv(1, mxZ * RCoordi)
        
        Sig_z[:, i] = -arrsum(J0 * fi_sz * dmxZ * (mxZ ** 2), axis=1)
        Sig_r[:, i] = arrsum(J0 * fi_sr1 * dmxZ * (mxZ ** 2), axis=1) - \
                      (1 / RCoordi) * arrsum(J1 * fi_sr2 * dmxZ * mxZ, axis=1)
        Sig_t[:, i] = arrsum(J0 * fi_st1 * dmxZ * (mxZ ** 2), axis=1) + \
                      (1 / RCoordi) * arrsum(J1 * fi_st2 * dmxZ * mxZ, axis=1)
        Tau_rz[:, i] = arrsum(J1 * fi_srz * dmxZ * (mxZ ** 2), axis=1)
        
        Disp_z[:, i] = (1 + nui) / Ei * arrsum(J0 * fi_w * dmxZ * mxZ, axis=1)
        Disp_r[:, i] = (1 + nui) / Ei * arrsum(J1 * fi_u * dmxZ * mxZ, axis=1)
    
    print("Step 9: Computing strains...")
    Eps_z, Eps_r, Eps_t, Eps_rz = calculate_strains(
        Sig_z, Sig_r, Sig_t, Tau_rz, E, PR, ZCoord[2]
    )
    
    # Prepare output
    reshapemat = [1, len_ZC * len_RC]
    RC_vec, ZC_vec = meshgrid(RCoord, ZCoord[0])
    RC_vec = squeeze(RC_vec.reshape(reshapemat, order='F'))
    ZC_vec = squeeze(ZC_vec.reshape(reshapemat, order='F'))
    
    output = {
        'stress_z': squeeze(Sig_z.reshape(reshapemat, order='F')),
        'stress_r': squeeze(Sig_r.reshape(reshapemat, order='F')),
        'stress_t': squeeze(Sig_t.reshape(reshapemat, order='F')),
        'stress_rz': squeeze(Tau_rz.reshape(reshapemat, order='F')),
        'strain_z': squeeze(Eps_z.reshape(reshapemat, order='F')),
        'strain_r': squeeze(Eps_r.reshape(reshapemat, order='F')),
        'strain_t': squeeze(Eps_t.reshape(reshapemat, order='F')),
        'strain_rz': squeeze(Eps_rz.reshape(reshapemat, order='F')),
        'disp_z': squeeze(Disp_z.reshape(reshapemat, order='F')),
        'disp_r': squeeze(Disp_r.reshape(reshapemat, order='F')),
        'r': RC_vec,
        'z': ZC_vec,
        'thick': h_layer,
        'PR': PR,
        'E': E,
        'CP': CP,
        'CR': CR,
        'RCoord': RCoord,
        'ZCoord': ZCoord,
        'runtime': time() - start_time
    }
    
    print(f"✓ Analysis complete! Runtime: {output['runtime']:.2f} seconds")
    
    return output


# ============================================================================
# Part 8: Complete Analysis Example
# ============================================================================

def run_complete_analysis():
    """
    Run a complete pavement analysis example.
    
    This demonstrates how to:
    1. Define pavement structure
    2. Set up analysis grid
    3. Run the analysis
    4. Generate visualizations
    5. Interpret results
    """
    print("=" * 70)
    print(" " * 20 + "PAVEMENT ANALYSIS")
    print("=" * 70)
    
    # Loading conditions
    CP = 120        # Contact pressure (psi)
    CR = 3.454      # Contact radius (inches)
    print(f"\n📍 Loading: {CP} psi over {CR:.3f} inch radius")
    
    # Layer properties
    h_layer = array([4.0, 6.0, 8.0])  # Thicknesses (inches)
    E = array([500000, 33000, 20000, 7000])  # Moduli (psi)
    PR = array([0.35, 0.45, 0.35, 0.20])  # Poisson's ratios
    
    print("\n🏗️  Layer Structure:")
    labels = ['Asphalt', 'Base', 'Subbase', 'Subgrade']
    print(f"{'Layer':<12} {'Thickness (in)':<18} {'E (ksi)':<12} {'ν':<8}")
    print("-" * 50)
    for i in range(len(h_layer)):
        print(f"{labels[i]:<12} {h_layer[i]:>8.1f}{'':<10} {E[i]/1000:>8.1f}{'':<4} {PR[i]:>6.2f}")
    print(f"{labels[-1]:<12} {'(infinite)':<18} {E[-1]/1000:>8.1f}{'':<4} {PR[-1]:>6.2f}")
    
    # Analysis points
    # TODO: Adjust num parameter for finer grid (25→50 for radial, 30→60 for depth)
    RC = insert(linspace(1, 16, num=50), 0, 0.001)  # Radial coordinates
    ZC = insert(linspace(5, 40, num=60), 0, array([0.0, 3.999, 4.5]))  # Depths
    ZC = Modify_coordinates(ZC, h_layer)
    
    print(f"\n📊 Analysis Grid: {len(ZC[0])} depths × {len(RC)} radial points")
    print(f"   Total: {len(ZC[0]) * len(RC)} calculation points")
    
    # Visualize structure
    print("\n🎨 Creating structure visualization...")
    plot_pavement_structure(h_layer, E, labels)
    
    # Run analysis
    print("\n🔄 Running MatLEA analysis...")
    print("-" * 70)
    output = MatLEA_complete(ZC, RC, CP, CR, E, PR, h_layer)
    print("-" * 70)
    
    # Summary statistics
    print(f"\n📈 Results Summary:")
    print(f"   Max vertical stress:    {output['stress_z'].min():10.2f} psi (compression)")
    print(f"   Max vertical strain:    {output['strain_z'].min():10.2e}")
    print(f"   Max surface deflection: {output['disp_z'].max():10.6f} in")
    
    # Create visualizations
    print("\n🎨 Creating result visualizations...")
    plot_contours(output, 'stress_z')
    plot_contours(output, 'strain_z')
    plot_contours(output, 'disp_z')
    
    print("\n" + "=" * 70)
    print(" " * 15 + "✓ ANALYSIS COMPLETE!")
    print("=" * 70)
    
    return output


# ============================================================================
# Main Execution
# ============================================================================

if __name__ == '__main__':
    print("\n" + "="*70)
    print(" "*20 + "CE361 PROJECT")
    print("="*70)
    
    # Test individual components
    print("\n[1/3] Testing coordinate modification...")
    test_modify_coordinates()
    
    print("\n[2/3] Testing Bessel zero finding...")
    test_bessel_zeros()
    
    # Run complete analysis
    print("\n[3/3] Running complete analysis...")
    results = run_complete_analysis()
    
    print("\n✅ All tasks completed!")
    print("📁 Check current directory for output images.")
    
    # TODO: Answer discussion questions
    print("\n" + "="*70)
    print("DISCUSSION QUESTIONS")
    print("="*70)
    print("""
    Q1: Stress Distribution
    - Where is the maximum vertical stress located?
      TODO: [Your answer here]
    - How does vertical stress decay with depth?
      TODO: [Your answer here]
    - How does it decay with radial distance?
      TODO: [Your answer here]
    
    Q2: Critical Locations
    - Where is tensile strain maximum? Why is this important?
      TODO: [Your answer here]
    - Where is shear stress maximum?
      TODO: [Your answer here]
    - What happens at layer interfaces?
      TODO: [Your answer here]
    
    Q3: Material Selection
    - What happens if you increase E₁ (asphalt stiffness)?
      TODO: [Your answer here]
    - What if you increase base thickness?
      TODO: [Your answer here]
    - Trade-off between stiff layers and flexible layers?
      TODO: [Your answer here]
    
    Q4: Design Implications
    - How would you use this analysis for pavement design?
      TODO: [Your answer here]
    - What failure modes should you check?
      TODO: [Your answer here]
    - Limitations of this elastic analysis?
      TODO: [Your answer here]
    """)
