from utils.recorder import record_audio
from utils.transcriber import transcribe_audio


def main():

    print("=" * 50)
    print("HINGLISH SPEECH TO TEXT")
    print("=" * 50)

    duration = int(
        input(
            "\nEnter recording duration (seconds): "
        )
    )

    audio_file = record_audio(duration)

    print("\nStarting Transcription...\n")

    transcript = transcribe_audio(audio_file)

    print("\nTRANSCRIPT")
    print("=" * 50)
    print(transcript)

    with open(
        "output/transcript.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(transcript)

    print(
        "\nTranscript saved successfully!"
    )


if __name__ == "__main__":
    main()