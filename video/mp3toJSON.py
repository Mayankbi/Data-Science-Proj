import whisper
import json
import os

# Load the Whisper model
model = whisper.load_model("large-v2")

# Folder containing your audio files
audios = os.listdir("audio")

# Process each audio file
for audio in audios:
    if audio.endswith(".mp3"):
        # Extract the topic title from the filename (after 'unknown_')
        title = audio.replace("unknown_", "").replace(".mp3", "")

        print(f"Processing: {title}")

        # Transcribe the audio
        result = model.transcribe(
            audio=f"audio/{audio}",
            language="hi",           # change to "en" if your audio is English
            task="translate",        # use "transcribe" if you don't want translation
            word_timestamps=False
        )

        # Create chunks with metadata
        chunks = []
        for segment in result["segments"]:
            chunks.append({
                "title": title,
                "start": segment["start"],
                "end": segment["end"],
                "text": segment["text"]
            })

        chunks_with_metadata = {
            "title": title,
            "chunks": chunks,
            "text": result["text"]
        }

        # Save output JSON file in "jsons" folder
        os.makedirs("jsons", exist_ok=True)
        json_filename = f"jsons/{title}.json"
        with open(json_filename, "w", encoding="utf-8") as f:
            json.dump(chunks_with_metadata, f, ensure_ascii=False, indent=4)

        print(f"✅ Saved: {json_filename}")
