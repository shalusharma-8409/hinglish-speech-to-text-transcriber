import sounddevice as sd
from scipy.io.wavfile import write


def record_audio(duration=10):

    sample_rate = 44100

    print("\nRecording Started...")

    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1
    )

    sd.wait()

    print("Recording Finished!")

    file_path = "audio/recordings/recording.wav"

    write(
        file_path,
        sample_rate,
        audio
    )

    return file_path