from sqlalchemy.orm import Session
from sqlalchemy import desc, asc
from model import TeamModel
from schema import TeamSchema


# Hàm lấy danh sách đội bóng
def get_teams(db: Session):
    teams = db.query(TeamModel).all()
    return teams


# Hàm lấy chi tiết thông tin đội bóng
def get_team_detail(id: int, db: Session):
    team_detail = db.query(TeamModel).filter(TeamModel.id == id).first()

    return team_detail


# Hàm thêm mới đội bóng
# Cách 1 
def add_teams(team: TeamSchema, db: Session):
    team_in = team.model_dump()
    new_team = TeamModel(**team_in)
    db.add(new_team)
    db.commit()
    db.refresh(new_team)
    return new_team

# Cách 2 (Dễ hiểu hơn)
def add_teams_2(team: TeamSchema, db: Session):

    new_team = TeamModel(
        country_name = team.country_name,
        coach_name = team.coach_name,
        group_name = team.group_name,
        points = team.points
    )

    db.add(new_team)
    db.commit()
    db.refresh(new_team)
    return new_team


# Hàm cập nhật
# Cách 1
def update_team_1(team_id: int, team: TeamSchema, db: Session):
    
    current_team = db.query(TeamModel).filter(TeamModel.id == team_id).first()

    if current_team is None:
        return None
    
    team_in = team.model_dump()

    for key, value in team_in.items():
        setattr(current_team, key, value)

    db.commit()
    db.refresh(current_team)

    return current_team


# Cách 2 (Dễ hiểu hơn)
def update_team_2(team_id: int, team: TeamSchema, db: Session):
    
    current_team = db.query(TeamModel).filter(TeamModel.id == team_id).first()

    if current_team is None:
        return None
    

    current_team.coach_name = team.coach_name
    current_team.country_name = team.country_name
    current_team.group_name = team.group_name
    current_team.points = team.points

    db.commit()
    db.refresh(current_team)

    return current_team


def delete_team(team_id: int, db: Session):
    
    current_team = db.query(TeamModel).filter(TeamModel.id == team_id).first()

    if current_team is None:
        return None
    
    db.delete(current_team)
    db.commit()

    return True


def search_team(keyword: str, db: Session):
    return db.query(TeamModel).filter(TeamModel.group_name.contains(keyword)).all()


def sort_team(db: Session, sorted: str):

    if sorted == "asc":
        return db.query(TeamModel).order_by(asc(TeamModel.points)).all()
    else: 
        return db.query(TeamModel).order_by(desc(TeamModel.points)).all()



