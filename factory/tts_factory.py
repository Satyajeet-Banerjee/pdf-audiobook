from tts.local_tts import LocalTTS
from tts.aws_polly import AWSPollyTTS
from tts.google_tts import GoogleTTSTTS

def get_tts(engine_type):

    if engine_type == "local":
        return LocalTTS()

    elif engine_type == "aws":
        return AWSPollyTTS()

    elif engine_type == "google":
        return GoogleTTSTTS()

    else:
        raise ValueError("Invalid TTS engine")