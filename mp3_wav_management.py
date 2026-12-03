from pydub import AudioSegment

# files
src = "chords_mp3/G_chord.mp3"
dst = "chords/G_chord.wav"

# convert wav to mp3
sound = AudioSegment.from_mp3(src)
sound.export(dst, format="wav")
