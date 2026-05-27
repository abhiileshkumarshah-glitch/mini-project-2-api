from pydantic import BaseModel
from typing import Optional, List

class ReviewCreate(BaseModel):
    rating: int
    comment: str

class ReviewResponse(BaseModel):
    id: int
    movie_id: int
    rating: int
    comment: str
    model_config = {"from_attributes": True}

class MovieCreate(BaseModel):
    title: str
    genre: str
    director: str
    year: int
    status: str = "want_to_watch"

class MovieUpdate(BaseModel):
    status: Optional[str] = None
    genre: Optional[str] = None

class MovieResponse(BaseModel):
    id: int
    title: str
    genre: str
    director: str
    year: int
    status: str
    reviews: List[ReviewResponse] = []
    model_config = {"from_attributes": True}