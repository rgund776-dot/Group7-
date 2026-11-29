import numpy as np

from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"

def compute_breathing_rate(signal, fs=40):
    """
    Compute breathing rate (breaths per minute) from a single breathing signal.
    Uses NumPy only.
    
    Parameters:
        signal : 1D NumPy array
        fs     : sampling frequency (default = 40 Hz)
    
    Returns:
        breathing_rate : float
    """

    # --- 1. Find local maxima -----------------------------------------
    # A point i is a maximum if:
    # signal[i] > signal[i-1] AND signal[i] > signal[i+1]
    # TODO: write code to detect peaks
    # peaks = ...
    previous_sample = signal[:-2]
    current_sample = signal[1:-1]
    next_sample = signal[2:]
    is_peak = (current_sample > previous_sample) & (current_sample > next_sample)
    peaks = np.where(is_peak)[0] + 1
    # --- 2. Compute intervals between consecutive peaks ---------------
    # intervals = np.diff(peaks)
    # TODO: compute intervals
    intervals = np.diff(peaks)
    # --- 3. Convert to seconds ----------------------------------------
    interval_seconds = intervals / fs
    # --- 4. Average breath duration -----------------------------------
    avg_duration = interval_seconds.mean()
    # --- 5. Convert to breaths per minute ------------------------------
    breathing_rate = 60 / avg_duration

    return breathing_rate

# breathing_signals = np.load(DATA_DIR /"breathing_signals.npy")
# # subject_info = pd.read_csv(DATA_DIR /"subject_info.csv")

# compute_breathing_rate(breathing_signals[:1000, 5])