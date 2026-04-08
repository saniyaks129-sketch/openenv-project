from pydantic import BaseModel

class Observation(BaseModel):
    message: str

class Action(BaseModel):
    category: str = ""
    priority: str = ""
    response: str = ""

class Reward(BaseModel):
    score: float