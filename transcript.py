from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs

def extract_video_id(url):
    query = urlparse(url)
    if query.hostname == 'youtu.be':
        return query.path[1:]
    elif query.hostname in ('www.youtube.com', 'youtube.com'):
        return parse_qs(query.query).get('v', [None])[0]
    return None

def get_transcript(video_url):
    video_id = extract_video_id(video_url)
    print(f"Extracted video ID: {video_id}")  # Debugging line
    if not video_id:
        return "Invalid YouTube URL"
    try:
        api = YouTubeTranscriptApi()
        transcript = api.fetch(video_id)
        return " ".join([t.text for t in transcript])
    except Exception as e:
        return f"Error fetching transcript: {str(e)}"
