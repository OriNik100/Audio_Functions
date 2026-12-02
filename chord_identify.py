from note_identify import *

def CFAR (
        signal,             # The signal to be analyzed
        gap_size=0,         # Estimated one-sided target width 
        ref_size=5,         # Number of one sided cells to be averaged
        bias = 1            # bias 
          ):

    # zero pad the signal
    pad = np.zeros(gap_size+ref_size)
    signal_padded = np.append(pad, signal)
    signal_padded = np.append(signal_padded, pad)

    thresholds = np.zeros_like(signal)
    for i in range(len(pad), len(signal)):
        averaged_cells = np.append(signal_padded[i-gap_size-ref_size:i-gap_size], signal_padded[i+gap_size:i+gap_size+ref_size])
        thresholds[i] = np.mean(averaged_cells) * bias

    return thresholds
