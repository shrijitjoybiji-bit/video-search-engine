from fastapi import APIRouter

from app.services.elasticsearch_service import (
    search_keyword,
    get_suggestion
)

router = APIRouter()


@router.get("/search")
def search(
    q: str,
    video_ids: str = None
):

    parsed_video_ids = None

    if video_ids:

        parsed_video_ids = (
            video_ids.split(",")
        )

    results = search_keyword(

        keyword=q,

        video_ids=parsed_video_ids
    )

    suggestion = None

    if len(results) == 0:

        suggestion = get_suggestion(q)

    return {

        "count": len(results),

        "suggestion": suggestion,

        "results": results
    }