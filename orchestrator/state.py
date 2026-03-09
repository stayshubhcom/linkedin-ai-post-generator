from pydantic import BaseModel
from typing import List, Optional


class PipelineState(BaseModel):

    topic: Optional[str] = None
    trend_sources: List[str] = []

    trend_score: Optional[float] = None

    strategy: Optional[str] = None
    hooks: List[str] = []
    post_body: Optional[str] = None

    best_hook: Optional[str] = None

    hashtags: List[str] = []

    media_type: Optional[str] = None

    media_prompt: Optional[str] = None
    media_files: List[str] = []

    quality_score: Optional[float] = None

    linkedin_post_id: Optional[str] = None
    
    controversy_score: Optional[float] = None
    trend_candidates: List[str] = []