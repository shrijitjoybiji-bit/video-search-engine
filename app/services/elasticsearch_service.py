from elasticsearch import Elasticsearch
from difflib import get_close_matches
from app.config import ELASTIC_URL, INDEX_NAME
from app.utils.stop_words import remove_stop_words

# Elasticsearch Connection
es = Elasticsearch(
    ELASTIC_URL,
    request_timeout=30
)


def create_index():
    """
    Create index if not exists.
    """

    if es.indices.exists(index=INDEX_NAME):
        print(f"{INDEX_NAME} already exists")
        return

    mapping = {
        "mappings": {
            "properties": {

                "video_id": {
                    "type": "keyword"
                },

                "video_path": {
                    "type": "keyword"
                },

                "original_filename": {
                     "type": "keyword"
                },

                "text": {
                    "type": "text"
                },

                "start_time": {
                    "type": "float"
                },

                "end_time": {
                    "type": "float"
                }
            }
        }
    }

    es.indices.create(
        index=INDEX_NAME,
        body=mapping
    )

    print(f"{INDEX_NAME} created successfully")


def index_transcript(
    video_id: str,
    video_path: str,
    original_filename: str,
    segments: list
):
    """
    Index transcript segments into Elasticsearch.
    """

    for segment in segments:

        document = {

            "video_id": video_id,

            "video_path": video_path,

            "original_filename": original_filename,

            "text": segment["text"],

            "start_time": segment["start"],

            "end_time": segment["end"]
        }

        es.index(
            index=INDEX_NAME,
            document=document
        )

    print(f"{len(segments)} segments indexed")


def search_keyword(
    keyword: str,
    video_ids: list = None
):
    keyword = remove_stop_words(
    keyword.strip()
)
    if not keyword:
     return []
    """
    Search transcript by keyword.
    If video_ids are provided,
    search only inside those videos.
    """

    # Single word => normal search
    # Multiple words => exact phrase search

    if " " in keyword.strip():

     text_query = {
        "match_phrase": {
            "text": {
                "query": keyword,
                "slop": 10
            }
        }
    }

    else:

        text_query = {
            "match": {
                "text": keyword
            }
        }

    # Filter multiple videos
    if video_ids:

        query = {
            "bool": {

                "filter": [
                    {
                        "terms": {
                            "video_id": video_ids
                        }
                    }
                ],

                "must": [
                    text_query
                ]
            }
        }

    else:

        query = text_query

    print("\n========== DEBUG ==========")
    print("VIDEO IDS =", video_ids)
    print("KEYWORD =", keyword)
    print("QUERY =", query)
    print("===========================\n")

    response = es.search(
        index=INDEX_NAME,
        body={
            "query": query,
            "highlight": {
                "fields": {
                    "text": {}
                }
            }
        }
    )

    print("SEARCH RESPONSE:")
    print(response)

    results = []

    for hit in response["hits"]["hits"]:

        source = hit["_source"]

        print("\nSOURCE:")
        print(source)

        highlighted_text = source["text"]

        if "highlight" in hit:
            highlighted_text = hit["highlight"]["text"][0]

        results.append({

    "video_id":
        source["video_id"],

    "video_path":
        source.get("video_path", ""),

    "original_filename":
        source.get("original_filename", ""),

    "text":
        highlighted_text,

    "start_time":
        source["start_time"],

    "end_time":
        source["end_time"]
})

    return results

def delete_video(
    video_id: str
):
    """
    Delete all transcript chunks for a video.
    """

    response = es.delete_by_query(
        index=INDEX_NAME,

        refresh=True,

        body={
            "query": {
                "term": {
                    "video_id": video_id
                }
            }
        }
    )

    print(
        "DELETE RESPONSE:",
        response
    )

    print(
        f"Deleted transcript for video: {video_id}"
    )
    
def get_all_videos():
    es.indices.refresh(
    index=INDEX_NAME
 )

    response = es.search(
    index=INDEX_NAME,
    body={
        "size": 1000
    }
 )

    videos = {}

    for hit in response["hits"]["hits"]:

        source = hit["_source"]

        if source["video_id"] not in videos:

            videos[source["video_id"]] = {

                "video_id":
                    source["video_id"],

                "video_path":
                    source["video_path"],

                "original_filename":
                    source.get(
                        "original_filename",
                        ""
                    )
            }

    return list(videos.values())
def get_vocabulary():

    response = es.search(
        index=INDEX_NAME,
        body={
            "size": 1000
        }
    )

    words = set()

    for hit in response["hits"]["hits"]:

        text = hit["_source"]["text"]

        for word in text.split():

            word = word.lower().strip(".,!?()[]{}\"'")

            if len(word) > 2:
                words.add(word)

    return list(words)
def get_suggestion(keyword):

    vocabulary = get_vocabulary()

    matches = get_close_matches(
        keyword.lower(),
        vocabulary,
        n=1,
        cutoff=0.5
    )

    if matches:
        return matches[0]
    print("VOCABULARY:")
    print(sorted(vocabulary))

    return None
def video_exists(filename: str):

    print("CHECKING:", filename)

    response = es.search(
        index=INDEX_NAME,
        body={
            "query": {
                "term": {
                    "original_filename": filename
                }
            }
        }
    )

    print("FOUND:", response["hits"]["total"]["value"])

    return response["hits"]["total"]["value"] > 0

