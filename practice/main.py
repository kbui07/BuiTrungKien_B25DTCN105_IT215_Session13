from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

import service
from database import get_db, Base, engine
from schema import TeamSchema


app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def test_sever():
    return {
        "message": "API đang chạy"
    }


# API lấy danh sách đội bóng
@app.get("/teams")
def get_teams(db: Session = Depends(get_db)):

    teams = service.get_teams(db)
    return {
        "message": "Danh sách các đội",
        "data": teams
    }


@app.get("/teams/search")
def search_teams(keyword: str, db: Session = Depends(get_db)):

    lst = service.search_team(keyword, db)
    return {
        "data": lst
    }

@app.get("/teams/sort")
def sort_team(sorted: str = "desc", db: Session = Depends(get_db)):

    sorted_tema = service.sort_team(db, sorted)

    return sorted_tema


# API lấy chi tiết thông tin đội bóng
@app.get("/teams/{team_id}")
def get_team_detail(team_id: int, db: Session = Depends(get_db)):
    team_detail = service.get_team_detail(team_id, db)

    if not team_detail:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thông tin đội"
        )
    
    return {
        "message": "Chi tiết đội",
        "data": team_detail
    }

# API Thêm mới 
@app.post("/teams")
def add_team(team: TeamSchema, db: Session = Depends(get_db)):
    new_team = service.add_teams(team, db)

    return {
        "message": "Thêm thành công",
        "data": new_team
    }


# API Cập nhật
@app.put("/teams/{team_id}")
def update_team(team: TeamSchema, team_id: int, db: Session = Depends(get_db)):
    updated_team = service.update_team_1(team_id, team, db)

    if updated_team is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thông tin đội"
        )
    
    return {
        "message": "Cập nhật thành công",
        "data": updated_team
    }


# API xóa
@app.delete("/teams/{team_id}")
def delete_team(team_id: int, db: Session = Depends(get_db)):

    deleted_team = service.delete_team(team_id, db)

    if deleted_team is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thông tin đội"
        )
    
    return {
        "message": "Đã xóa thành công",
        "data": None
    }



