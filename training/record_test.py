import sounddevice as sd
import soundfile as sf

SAMPLE_RATE = 16000
DURATION = 3

print("Recording starts in 2 seconds...")
sd.sleep(2000)

print("Speak now!")

audio = sd.rec(
    int(DURATION * SAMPLE_RATE),
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype="float32"
)

sd.wait()

sf.write("test_recording.wav", audio, SAMPLE_RATE)

print("Saved as test_recording.wav")