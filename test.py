from voice.microphone import Microphone
from voice.stt import SpeechToText

mic = Microphone()
stt = SpeechToText()

print("Speak...")

wav = mic.record(seconds=5)

text = stt.transcribe(wav)

print(text)