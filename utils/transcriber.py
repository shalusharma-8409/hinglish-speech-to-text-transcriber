from faster_whisper import WhisperModel

print("Loading model...")

model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

print("Model loaded successfully!")


def transcribe_audio(audio_path):

    print("Inside transcribe_audio()")

    segments, info = model.transcribe(
        audio_path,
        beam_size=5
    )

    print("Transcription started")

    transcript_lines = []

    for segment in segments:

        line = (
            f"[{segment.start:.2f}s - {segment.end:.2f}s] "
            f"{segment.text}"
        )

        print(line)

        transcript_lines.append(line)

    transcript = "\n".join(transcript_lines)

    return transcript