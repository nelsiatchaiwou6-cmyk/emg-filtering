from scipy.signal import butter, sosfiltfilt
import numpy as np
from scipy.ndimage import uniform_filter1d
def bandpass_filter(signal, fs, low=20, high=400, order=4):
    sos = butter(order, [low, high], btype="bandpass", fs=fs, output="sos")
    return sosfiltfilt(sos, signal)

def rectify(signal):
    return np.abs(signal)

def moving_average_envelope(signal, fs, window_ms=250):
    size = int (window_ms / 1000 * fs)
    return uniform_filter1d(signal, size = size )

def normalize(signal):
    return (signal - np.min(signal)) / (np.max(signal) - np.min(signal))


def cocontraction(env_a, env_b, threshold=0.3):
    both_active = (env_a >threshold) & (env_b > threshold)
    return 100 * np.mean(both_active)

def activation_ratio(agonist, antagonist, fs, t_start, t_stop):
    i0 = int(t_start * fs)
    i1 = int(t_stop * fs)
    area_ago = np.sum(agonist[i0:i1])
    area_antago = np.sum(antagonist[i0:i1])
    return area_antago / area_ago