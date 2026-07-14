import sounddevice as sd
import soundfile as sf
import numpy as np

samplerate = 16000

frames = []

stream = None


def audio_callback(indata, frames_count, time, status):

    if status:
        print(status)

    frames.append(indata.copy())


def start_recording():

    global stream
    global frames

    frames = []

    stream = sd.InputStream(
        samplerate=samplerate,
        channels=1,
        callback=audio_callback
    )

    stream.start()


def stop_recording():

    global stream
    global frames

    stream.stop()
    stream.close()

    audio = np.concatenate(
        frames,
        axis=0
    )

    audio_path = "recordings/audio.wav"

    sf.write(
        audio_path,
        audio,
        samplerate
    )

    return audio_path