from config import TTS_ENGINE
from pipeline.pipeline import run_pipeline
from factory.tts_factory import get_tts

def main():

    pdf_path = input("Enter PDF path: ")

    chunks = run_pipeline(pdf_path)
    tts = get_tts(TTS_ENGINE)

    print("🎧 Generating audiobook...")

    full_text = " ".join(chunks)

    # Save as WAV only
    output_file = "audiobook.wav"

    print("🔊 Generating WAV file...")
    tts.save_to_wav(full_text, output_file)

    print(f"✅ Done! Audiobook saved as {output_file}")

if __name__ == "__main__":
    main()