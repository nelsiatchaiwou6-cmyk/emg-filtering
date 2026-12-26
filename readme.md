# emg-filtering

A small Python project that processes surface EMG (electromyography) signals: band-pass filtering, rectification, envelope extraction and normalisation, followed by two muscle-coordination measures, co-contraction and activation ratio.

## Pipeline

1. **Band-pass filter** (4th-order Butterworth, 20-400 Hz, zero-phase)
2. **Rectification** (absolute value)
3. **Envelope** (moving average over a 250 ms window)
4. **Normalisation** (scaled between 0 and 1)

## Measures

- **Co-contraction**: percentage of time during which two muscles are both above a threshold (default 0.3).
- **Activation ratio**: antagonist activity divided by agonist activity over a chosen time window.

## Usage

```python
from pipeline import bandpass_filter, rectify, moving_average_envelope, normalize

filtered = bandpass_filter(emg, fs)
rectified = rectify(filtered)
envelope = moving_average_envelope(rectified, fs)
normalised = normalize(envelope)
```

## Demo

`emgfiltering.py` runs the full pipeline on two simulated muscles and prints their co-contraction and activation ratio.

## Requirements

numpy, scipy, matplotlib, pandas, openpyxl

## Results on real recordings

The pipeline was tested on a 30 s recording of two leg muscles, the rectus femoris (RF) and the tibialis anterior (TA), sampled at 2148 Hz.

- **Co-contraction: 47.7 %.** Both muscles were above 30 % of their normalised activity for almost half of the recording.
- **Activation ratio (TA / RF) between 5 s and 25 s: 0.84.** The TA activity was about 84 % of the RF activity.

Each muscle is normalised between its own minimum and maximum, so these values describe relative activity, not absolute force. Normalising with a maximal voluntary contraction (MVC) recorded separately would be a more rigorous approach.

## Real data

`lire_signaux.py` reads Excel recordings (about 30 s, 8 leg muscles, 2148 Hz). The recordings are not included in this repository.
