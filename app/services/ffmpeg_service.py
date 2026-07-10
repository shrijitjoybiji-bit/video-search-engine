import subprocess


def extract_audio(
        video_path,
        output_path
):

    command = [

        "ffmpeg",

        "-i",
        video_path,

        "-vn",

        "-acodec",
        "pcm_s16le",

        "-ar",
        "16000",

        "-ac",
        "1",

        output_path
    ]

    subprocess.run(
        command,
        check=True
    )

    return output_path