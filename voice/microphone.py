import sounddevice as sd
import soundfile as sf


class Microphone:

    def __init__(self, samplerate=16000):
        self.samplerate = samplerate

    def record(self, filename="input.wav", seconds=5):

        print(f"Recording for {seconds} seconds...")

        audio = sd.rec(
            int(seconds * self.samplerate),
            samplerate=self.samplerate,
            channels=1,
            dtype="int16",
        )

        sd.wait()

        print("Recording finished.")

        print("Shape:", audio.shape)
        print("Max amplitude:", audio.max())
        print("Min amplitude:", audio.min())

        sf.write(filename, audio, self.samplerate)

        print(f"Saved to {filename}")

    
        print(sd.query_devices())

        print(sd.default.device)    

        return filename