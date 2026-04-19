import pyttsx3
from tts.base import TTSBase

class LocalTTS(TTSBase):

    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 170)

    def save_to_wav(self, text, file_path):
        self.engine.save_to_file(text, file_path)
        self.engine.runAndWait()