import pyttsx3
import threading
import queue

speech_queue = queue.Queue()

def speech_worker():

    engine = pyttsx3.init()

    engine.setProperty("rate", 150)

    while True:

        message = speech_queue.get()

        if message is None:
            break

        engine.say(message)
        engine.runAndWait()

        speech_queue.task_done()


thread = threading.Thread(
    target=speech_worker,
    daemon=True
)

thread.start()


def speak(message):

    speech_queue.put(message)