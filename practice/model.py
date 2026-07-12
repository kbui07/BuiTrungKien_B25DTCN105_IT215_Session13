from database import Base
from sqlalchemy import Column, Integer, String

class TeamModel(Base):

    __tablename__ = "teams"

    id = Column(
        Integer,
        primary_key=True
    )

    country_name = Column(
        String(150),
        nullable=False
    )

    coach_name = Column(
        String(150),
        nullable=False
    )

    group_name = Column(
        String(150),
        nullable=False
    )

    points = Column(
        Integer,
        nullable=False
    )



