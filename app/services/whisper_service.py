from faster_whisper import WhisperModel

model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

def transcribe_audio(audio_path):

    segments, info = model.transcribe(
        audio_path,
        beam_size=5
    )

    final_segments = []

    current_text = ""
    current_start = None
    current_end = None

    MAX_CHARS = 120

    for segment in segments:

        text = segment.text.strip()

        if not text:
            continue

        if current_start is None:
            current_start = segment.start

        current_text += " " + text
        current_end = segment.end

        if len(current_text) >= MAX_CHARS:

            final_segments.append({

                "text": current_text.strip(),

                "start": round(current_start, 2),

                "end": round(current_end, 2)
            })

            current_text = ""
            current_start = None
            current_end = None

    # leftover chunk
    if current_text:

        final_segments.append({

            "text": current_text.strip(),

            "start": round(current_start, 2),

            "end": round(current_end, 2)
        })

    print("\n===== FINAL SEGMENTS =====")

    for s in final_segments:
        print(s)

    print("==========================\n")

    return final_segments