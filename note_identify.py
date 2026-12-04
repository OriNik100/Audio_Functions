from numpy import zeros, zeros_like
import numpy as np
import matplotlib.pyplot as plt

import scipy.io.wavfile as wav
import scipy.io as io
from sound_funcs import record, OUTPUT_FILENAME


from analysis_functions import *

########################
# Function Definitions
########################

def note_identify (f_max):
    """
    input:      f_max \n
    outputs:    The note, The closest frequency 
    """

    note_lists_dictionaries = {
    'A'  : [55,     110,    220,    440,    880,      1760,    3520,    7040,     14080],
    'As' : [58.27,  116.54, 233.08, 466.16, 932.33,   1864.66, 3729.31, 7458.62,  14917.24],
    'B'  : [61.74,  123.47, 246.94, 493.88, 987.77,   1975.53, 3951.07, 7902.13,  15804.26],
    'C'  : [65.41,  130.81, 261.63, 523.25, 1046.50,  2093.00, 4186.01, 8372.02,  16744.04],
    'Cs' : [69.30,  138.59, 277.18, 554.37, 1108.73,  2217.46, 4434.92, 8869.84,  17739.69],
    'D'  : [73.42,  146.83, 293.66, 587.33, 1174.66,  2349.32, 4698.64, 9397.27,  18794.55],
    'Ds' : [77.78,  155.56, 311.13, 622.25, 1244.51,  2489.02, 4978.03, 9956.06,  19912.13],
    'E'  : [82.41,  164.81, 329.63, 659.25, 1318.51,  2637.02, 5274.04, 10548.08, 21096.16],
    'F'  : [87.31,  174.61, 349.23, 698.46, 1396.91,  2793.83, 5587.65, 11175.30, 22350.60],
    'Fs' : [92.50,  185.00, 369.99, 739.99, 1479.98,  2959.96, 5919.91, 11839.82, 23679.64],
    'G'  : [98.00,  196.00, 392.00, 783.99, 1567.98,  3135.96, 6271.93, 12543.85, 25087.71],
    'Gs' : [103.83, 207.65, 415.30, 830.61, 1661.22,  3322.44, 6644.88, 13289.75, 26579.50]}

    # Identify the note
    """
    Can be done by making a new matrix (12 lists) and going through them one-by-one.        O(n*m)
    Can also be done using 2-D binary search.                                               O(log(n)*log(m))
    Can also be done by finding the matching collumn then going through it.                 O(m+n)
    """
    closest_note = 'A'
    closest_f = 55
    df = float('inf')
    for n, arr in note_lists_dictionaries.items():
        for f in arr:
            if np.abs(f-np.abs(f_max)) < df:
                df = np.abs(f-np.abs(f_max))
                closest_f = f
                closest_note = n

    return closest_note, closest_f

########################
# Parameter Definitions
########################

file = OUTPUT_FILENAME              # file name
                                    # FFT size
B = 5000                              # one-sided bandwidth

samplerate, sound = wav.read(file)
t = np.arange(len(sound)) / samplerate
N_FFT = max(2**14, len(t))

print(sound.shape)
try:
    num_of_channels = sound.shape[1]
except:
    num_of_channels = 1
    sound_temp = sound
    sound = zeros([len(sound_temp),1], dtype=complex)
    for i in range(len(sound)):
        sound[i] = sound_temp[i]

########################
# The main code
########################

if __name__ == "__main__":
    # Check the number of channels
    print(f'number of channels: {num_of_channels}')

    # The complete signal (summing up all the channels)
    sound_tot = np.zeros_like(t, dtype=complex)
    for k in range(num_of_channels):
        sound_tot += sound[:, k]

    # Plot the sound file
    plt.figure()
    plt.plot(t, sound_tot)

    # FFT on each channel seperately and on the total signal
    sound_f = np.zeros([N_FFT, num_of_channels], dtype=complex)
    sound_tot_f = np.zeros(N_FFT)

    for k in range(num_of_channels):
        sound_f[:, k] = np.fft.fft(sound[:, k], N_FFT)
        sound_tot_f += np.abs(sound_f[:, k])

    # normalize
    sound_tot_f_normalized = sound_tot_f / np.max(sound_tot_f)

    f = np.fft.fftfreq(N_FFT, d=1/samplerate)

    plt.figure()
    plt.semilogy(f, np.real(sound_tot_f))


    # Computing The maximal frequency
    f_max = np.abs(f[np.argmax(sound_tot_f)])
    print(f'max power is located at f = {f_max}')

    # Identifying the note
    note, f_closest = note_identify(f_max=f_max)
    print(f'The note: {note}\nFrequency difference: {np.abs(f_max-f_closest)}')

    # Power Spectral Density (PSD) computation

    plt.show()

