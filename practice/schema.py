from pydantic import BaseModel, Field

class TeamSchema(BaseModel):
    country_name: str = Field(..., min_length=1)
    coach_name: str = Field(..., min_length=1)
    group_name: str = Field(..., min_length=1)
    points: int = Field(..., ge=0)

