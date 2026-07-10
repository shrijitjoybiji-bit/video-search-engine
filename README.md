# Video Search Engine

## Overview

A FastAPI-based application that transcribes uploaded videos using Whisper and enables keyword-based transcript search using Elasticsearch.

## Workflow

Video Upload
→ Duplicate Check
→ FFmpeg Audio Extraction
→ Whisper Transcription
→ Elasticsearch Indexing
→ Transcript Search
→ Fuzzy Suggestion (if no result)
→ Timestamp Result
→ Video Playback

## Tech Stack

* Python
* FastAPI
* FFmpeg
* OpenAI Whisper
* Elasticsearch
* Docker

## Data Storage

* Videos → uploads/
* Audio Files → uploads/
* Transcripts → Elasticsearch (video_transcripts)
* Elasticsearch runs inside Docker

## APIs

### Upload Video

POST /upload

### Search Transcript

GET /search?q=keyword

### Search Within Videos

GET /search?q=keyword&video_ids=<id1,id2>

### Get Uploaded Videos

GET /videos

### Delete Video

DELETE /video/{video_id}

### Upload Video

```http
POST /upload
```

### Search Transcript

```http
GET /search?q=keyword
```

### Search Within Video

```http
GET /search?q=keyword&video_id=<video_id>
```

## Run Project

```bash
pip install -r requirements.txt

docker start elasticsearch

python run.py
```

## Swagger

```text
http://127.0.0.1:8000/docs
```

## Features

* Multi-Video Upload
* Duplicate Upload Detection
* Whisper Speech-to-Text Transcription
* Elasticsearch Transcript Indexing
* Keyword Search
* Phrase Search
* Search Across Multiple Videos
* Timestamp-Based Navigation
* Video Playback from Search Results
* Highlighted Search Matches
* Video Deletion
* Stop Word Filtering
* Fuzzy Search Suggestions
* Search Result Count
* Dockerized Elasticsearch

## Search Features

* Single Keyword Search
* Multi-Word Phrase Search
* Stop Word Removal
* Highlighted Search Matches
* Fuzzy Suggestions for Misspelled Words

# Prerequisites

Before running the project, install the following:

## Python

Python 3.11+

Verify:

```bash
python --version
```

## FFmpeg

Install FFmpeg and ensure it is added to PATH.

Verify:

```bash
ffmpeg -version
```

## Docker

Install Docker Desktop.

Verify:

```bash
docker --version
```

## Elasticsearch

Pull and start Elasticsearch:

```bash
docker pull docker.elastic.co/elasticsearch/elasticsearch:8.13.4

docker run -d ^
  --name elasticsearch ^
  -p 9200:9200 ^
  -e discovery.type=single-node ^
  docker.elastic.co/elasticsearch/elasticsearch:8.13.4
```
