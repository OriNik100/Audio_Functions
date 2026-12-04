from note_identify import *
from scipy.signal import find_peaks


def rms(y):
    return np.sqrt(np.mean(y**2))


def CFAR (
        signal,             # The signal to be analyzed
        gap_size=2,         # Estimated one-sided target width 
        ref_size=30,        # Number of one sided cells to be averaged
        bias = 8           # bias 
          ):
    """
    This algorithm calculates an array of dynamic thresholds for a given signal.
    """
    # zero pad the signal
    pad = np.zeros(gap_size+ref_size)
    signal_padded = np.append(pad, signal)
    signal_padded = np.append(signal_padded, pad)

    thresholds = np.zeros_like(signal, dtype=float)
    for i in range(len(pad), len(signal)+len(pad)):
        averaged_cells = np.append(signal_padded[i-gap_size-ref_size:i-gap_size], signal_padded[i+gap_size+1:i+gap_size+ref_size+1])
        if i == 100:
            print(f'length of averaged cells = {len(averaged_cells)}')
        thresholds[i-len(pad)] = rms(averaged_cells) * bias

    return thresholds

if __name__ == '__main__':

    sound_f = np.zeros([N_FFT//2-1, num_of_channels], dtype=complex)
    sound_tot_f = np.zeros(N_FFT//2-1)
    
    for k in range(num_of_channels):
        sound_f[:, k] = np.fft.fft(sound[:, k], N_FFT)[1:N_FFT//2]
        sound_tot_f += np.abs(sound_f[:, k])

    # nomalize to enable faster geometric mean calculation
    sound_tot_f_normalized = sound_tot_f / np.max(sound_tot_f)
    f = np.fft.fftfreq(N_FFT, d=1/samplerate)[1:N_FFT//2]

    thresholds = CFAR(signal=sound_tot_f_normalized)

    # 
    dominant_freqs = []
    for i, s in enumerate(sound_tot_f_normalized):
        if s >= thresholds[i]:
            dominant_freqs.append(f[i])

    print(f'dominant fequencies = {dominant_freqs}')
    print(f'dominant fequency count = {len(dominant_freqs)}')


    plt.figure()
    plt.plot(f, sound_tot_f_normalized)
    plt.plot(f, thresholds)

    notes_set = set()
    for i, freq in enumerate(dominant_freqs):
        note, f_closest = note_identify(freq)
        if np.abs(f_closest-freq) < f_closest / 48:
            notes_set.add(note)

    print(notes_set)



    #dominant_freqs_2 = [find_peaks(sound_tot_f)[i] for i in range(len(find_peaks(sound_tot_f)))][0]
    #print(f'dominant fequency count = {len(dominant_freqs_2)}')
    #print(dominant_freqs_2)
    #notes_set = set()
    #for i, freq in enumerate(dominant_freqs_2):
    #    note, f_closest = note_identify(freq)
    #    if np.abs(f_closest-freq) < f_closest / 48:
    #        notes_set.add(note)
#
    #print(notes_set)

    plt.show()
