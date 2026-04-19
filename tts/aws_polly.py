from tts.base import TTSBase

class AWSPollyTTS(TTSBase):
    def speak(self, text):
        raise NotImplementedError("AWS Polly not implemented yet")