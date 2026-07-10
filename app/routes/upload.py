import os
import uuid

from typing import List

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException
)

from app.services.ffmpeg_service import (
    extract_audio
)

from app.services.whisper_service import (
    transcribe_audio
)

from app.services.elasticsearch_service import (
    index_transcript,
    get_all_videos,
    video_exists,
    delete_video
)
import inspect

print("UPLOAD FILE:", __file__)
print("INDEX FUNCTION:", inspect.signature(index_transcript))

router = APIRouter()


UPLOAD_DIR = "uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


@router.post("/upload")
async def upload_video(
    files: List[UploadFile] = File(...)
):
    """
    Upload multiple videos
    Extract audio
    Generate transcript
    Index transcript in Elasticsearch
    """

    try:

        uploaded_videos = []

        for file in files:

            # Unique video ID
            video_id = str(
                uuid.uuid4()
            )

            original_filename = file.filename
            
            if video_exists(original_filename):

                 uploaded_videos.append({

                 "status": "already_exists",

                "original_filename": original_filename

                 })

                 continue

            # File extension
            extension = (
                file.filename
                .split(".")[-1]
            )

            # Save video
            video_path = (
                f"{UPLOAD_DIR}/{video_id}.{extension}"
            )

            with open(
                video_path,
                "wb"
            ) as buffer:

                buffer.write(
                    await file.read()
                )

            # Audio path
            audio_path = (
                f"{UPLOAD_DIR}/{video_id}.wav"
            )

            # Extract audio
            extract_audio(
                video_path,
                audio_path
            )

            # Whisper transcription
            segments = transcribe_audio(
                audio_path
            )

            # Elasticsearch indexing
            index_transcript(
                video_id=video_id,
                video_path=video_path,
                original_filename=original_filename,
                segments=segments
            )

            uploaded_videos.append({

              "video_id": video_id,

              "video_path": video_path,

              "original_filename": original_filename,

              "total_segments": len(segments)
            })

        return {

            "status": "success",

            "total_uploaded": len(uploaded_videos),

            "videos": uploaded_videos
        }

    except Exception as e:
         raise HTTPException(
             status_code=500,
             detail=str(e)
            )
 
@router.get("/videos")
def get_videos():

    return get_all_videos()

@router.delete("/video/{video_id}")
def remove_video(video_id: str):

    delete_video(video_id)

    return {
        "status": "deleted",
        "video_id": video_id
    }