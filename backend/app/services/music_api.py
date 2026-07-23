import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class iTunesMusicService:
    def __init__(self):
        self.base_url = "https://itunes.apple.com/search"
        self.session = requests.Session()
        
        # Exponential Backoff for API limits
        retries = Retry(total=3, backoff_factor=0.5, status_forcelist=[429, 500, 502, 503, 504], allowed_methods=["GET"])
        adapter = HTTPAdapter(max_retries=retries)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

    def search_tracks(self, q: str, fetch_limit: int) -> List[Dict[str, Any]]:
        params = {"term": q, "entity": "song", "media": "music", "limit": fetch_limit}
        
        try:
            response = self.session.get(self.base_url, params=params, timeout=5)
            response.raise_for_status()
        except requests.exceptions.RequestException:
            return []
            
        results = response.json().get('results', [])
        formatted_tracks = []
        
        for track in results:
            track_id = track.get('trackId')
            preview_url = track.get('previewUrl')
            
            if not track_id or not preview_url:
                continue
                
            artwork = track.get('artworkUrl100', '')
            hd_artwork = artwork.replace("100x100bb.jpg", "600x600bb.jpg") if artwork else None
            
            formatted_tracks.append({
                "track_id": str(track_id),
                "track_name": track.get('trackName', 'Unknown Title'),
                "artist_name": track.get('artistName', 'Unknown Artist'),
                "album_name": track.get('collectionName', 'Unknown Album'),
                "thumbnail": hd_artwork,
                "preview_audio_url": preview_url,
                "store_url": track.get('trackViewUrl', ''),
            })
            
        return formatted_tracks