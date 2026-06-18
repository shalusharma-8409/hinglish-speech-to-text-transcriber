# Hinglish Speech-to-Text Transcriber

## Overview

A Python-based Speech-to-Text application that records audio from a microphone and automatically converts speech into text using Faster-Whisper. The project is designed to support Hinglish speech transcription and save the generated transcript to a text file.

## Features

* 🎤 Record audio directly from the microphone
* 📝 Automatic speech-to-text transcription
* 🇮🇳 Hinglish speech support
* 💾 Save transcripts as text files
* ⏱ Timestamp-based transcription output
* 🚀 Simple and easy-to-use Python implementation

## Technologies Used

* Python
* Faster-Whisper
* SoundDevice
* NumPy
* SciPy

## Project Structure

```text
SpeechToText_Project/
│
├── app.py
├── README.md
├── requirements.txt
│
├── audio/
│   └── recordings/
│
├── output/
│   └── transcript.txt
│
└── utils/
    ├── recorder.py
    ├── transcriber.py
    ├── file_handler.py
    └── __init__.py
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python app.py
```

Enter the recording duration in seconds, speak through the microphone, and the application will automatically generate and save the transcript.

## Future Improvements

* GUI Interface (Tkinter)
* PDF Export Support
* Speaker Identification
* Real-Time Transcription
* Multiple Language Support

## Author

Shalu Sharma
