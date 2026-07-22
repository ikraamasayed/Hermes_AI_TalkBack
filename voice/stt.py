from faster_whisper import WhisperModel


class SpeechToText:

    def __init__(
        self,
        model_size="small",
        device="auto",
        compute_type="int8",
    ):
        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type,
        )

    def transcribe(self, audio_path):

        segments, _ = self.model.transcribe(
            audio_path,
            beam_size=5,
        )

        return "".join(
            segment.text
            for segment in segments
        ).strip()