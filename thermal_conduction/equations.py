import numpy as np
import pyfftw
from pyfftw.interfaces import numpy_fft as fftw
pyfftw.interfaces.cache.enable()


def heat_diffusion_1D_fourier(material, length=100, n_points=100, time_total=50):
    """
    Solves the 1D heat diffusion equation using the Fourier spectral method,
    accelerated with pyFFTW (FFTW backend).
    """
    alpha = material.thermal_diffusivity

    # Initial temperature distribution
    T0 = pyfftw.empty_aligned(n_points, dtype="complex128")
    T0[:] = 300.0
    T0[n_points // 2] = 500.0

    # Wavenumbers for the FFT
    dx = length / n_points
    k = 2 * np.pi * fftw.fftfreq(n_points, d=dx)

    # Aligned arrays for pyFFTW (better performance)
    input_array = pyfftw.empty_aligned(n_points, dtype="complex128")
    output_array = pyfftw.empty_aligned(n_points, dtype="complex128")

    # Build the FFT plan (forward transform)
    fft_forward = pyfftw.FFTW(input_array, output_array, direction="FFTW_FORWARD")

    input_array[:] = T0
    fft_forward()
    T0_hat = output_array.copy()

    # Apply the exact decay solution in frequency space
    decay = np.exp(-alpha * k**2 * time_total)
    T_hat = T0_hat * decay

    # Inverse transform (back to real space)
    input_array_inv = pyfftw.empty_aligned(n_points, dtype="complex128")
    output_array_inv = pyfftw.empty_aligned(n_points, dtype="complex128")
    fft_inverse = pyfftw.FFTW(input_array_inv, output_array_inv, direction="FFTW_BACKWARD")

    input_array_inv[:] = T_hat
    fft_inverse()

    T = np.real(output_array_inv) / n_points  # normalize (FFTW doesn't auto-normalize)

    return T