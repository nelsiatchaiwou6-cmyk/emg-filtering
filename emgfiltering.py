import numpy as np 
import matplotlib.pyplot as plt
from scipy.signal import butter, sosfiltfilt
from pipeline import bandpass_filter, rectify, moving_average_envelope, normalize, cocontraction, activation_ratio
from scipy.ndimage import uniform_filter1d


fs = 2000
t = np.arange(0, 3, 1/fs)
print(len(t))
activation = np.where((t > 1) & (t < 2), 1.0, 0.1)
emg = np.random.randn(len(t)) * activation 

emg_filtre = bandpass_filter(emg, fs)
emg_rect = rectify(emg_filtre)
emg_env = moving_average_envelope(emg_rect, fs)
emg_norm = normalize(emg_env)

activation2 = np.where((t>1.5) & (t<2.5), 1.0, 0.1)
emg2 = np.random.randn(len(t)) * activation2
emg2_filtre = bandpass_filter(emg2, fs)
emg2_rect = rectify(emg2_filtre)
emg2_env = moving_average_envelope(emg2_rect, fs)
emg2_norm = normalize(emg2_env)
pourcentage = cocontraction(emg_norm, emg2_norm)
print(f"Co-contraction : {pourcentage:.1f} %")

ratio = activation_ratio(emg_norm, emg2_norm, fs, 1.5, 2.5)
print(f"Ratio d'activation : {ratio:.2f}")

plt.plot (t, emg_norm, label="muscle 1")
#plt.plot (t, emg_filtre, label="brut")
plt.plot(t, emg2_norm, label = "muscle2")
#plt.plot(t, emg_env)
plt.legend()
plt.xlabel("Temps (s)")
plt.show()
