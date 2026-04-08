from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, SessionLocal, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()


# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/players")
def create(player: schemas.PlayerCreate, db: Session = Depends(get_db)):
    return crud.create_player(db, player)


@app.get("/players")
def read(db: Session = Depends(get_db)):
    return crud.get_players(db)


@app.get("/players/{player_id}")
def read_one(player_id: int, db: Session = Depends(get_db)):
    player = crud.get_player(db, player_id)
    if not player:
        raise HTTPException(status_code=404, detail="Player not found")
    return player


@app.put("/players/{player_id}")
def update(player_id: int, player: schemas.PlayerCreate, db: Session = Depends(get_db)):
    updated = crud.update_player(db, player_id, player)
    if not updated:
        raise HTTPException(status_code=404, detail="Player not found")
    return updated


@app.delete("/players/{player_id}")
def delete(player_id: int, db: Session = Depends(get_db)):
    if not crud.delete_player(db, player_id):
        raise HTTPException(status_code=404, detail="Player not found")
    return {"message": "Deleted successfully"}