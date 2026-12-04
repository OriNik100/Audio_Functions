from pydub import AudioSegment

import pyaudio
import wave
import keyboard
import time

# Constants and Definitions
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100
CHUNK = 1024
OUTPUT_FILENAME = "recorded_file.wav"

def record(format=FORMAT, channels=CHANNELS, rate=RATE, chunk=CHUNK, dst=OUTPUT_FILENAME):

    audio = pyaudio.PyAudio()
    stream = audio.open(format=format, channels=channels, rate=rate, input=True, frames_per_buffer=chunk)

    frames = []
    print("Press SPACE to start recording.")
    keyboard.wait("space")
    print("Recording... Press SPACE to stop.")
    time.sleep(0.2)

    while True:
        try:
            data = stream.read(CHUNK)
            frames.append(data)
        except KeyboardInterrupt:
            break
        if keyboard.is_pressed("space"):
            print("Stopping recording...")
            time.sleep(0.2)
            break

    stream.stop_stream()
    stream.close()
    audio.terminate()

    # Making a .wav file from the recording
    wave_file = wave.open(dst, 'wb')
    wave_file.setnchannels(CHANNELS)
    wave_file.setsampwidth(audio.get_sample_size(FORMAT))
    wave_file.setframerate(RATE)
    wave_file.writeframes(b''.join(frames))
    wave_file.close

def mp3_to_wav (src, dst):
    # convert wav to mp3
    sound = AudioSegment.from_mp3(src)
    sound.export(dst, format="wav")


if __name__ == '__main__':
    src = "chords_mp3/G_chord.mp3"
    dst = "chords/G_chord.wav"

    record(dst=OUTPUT_FILENAME)





