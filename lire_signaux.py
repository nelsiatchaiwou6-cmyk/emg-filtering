import pandas as pd
import matplotlib.pyplot as plt
from pipeline import bandpass_filter, rectify, moving_average_envelope, normalize, cocontraction, activation_ratio

df = pd.read_excel("Run_number_341_Baseline_Rep_1.1.xlsx", header=None, skiprows=12)
print(df.shape)


fs = 2148.148
t = df[0].to_numpy()[232:64466]
rf = df[1].to_numpy()[232:64466]
ta = df[5].to_numpy()[232:64466]

ta_filtre = bandpass_filter(ta, fs)
ta_rect = rectify(ta_filtre)
ta_env = moving_average_envelope(ta_rect, fs)
ta_norm = normalize(ta_env)

rf_filtre = bandpass_filter(rf, fs)
rf_rect = rectify(rf_filtre)
rf_env = moving_average_envelope(rf_rect, fs)
rf_norm = normalize(rf_env)

pourcentage = cocontraction(rf_norm, ta_norm)
print(f"Co-contraction :{pourcentage:.1f} %")
ratio = activation_ratio(rf_norm, ta_norm, fs, 5, 25)
print(f"Ratio d'activation : {ratio:.2f}")
plt.xlabel("Temps (s)")
plt.plot(t, rf_norm, label="RF")
plt.plot(t, ta_norm, label="TA")
plt.legend()
plt.show()