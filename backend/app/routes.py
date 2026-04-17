from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import Hero, News, Role

router = APIRouter()


@router.get("/")
def root():
    return {"message": "Deadlock backend with SQLite is running"}


@router.get("/api/heroes")
def get_heroes(db: Session = Depends(get_db)):
    heroes = db.query(Hero).all()
    return [
        {
            "id": hero.id,
            "name": hero.name,
            "role": hero.role.name if hero.role else None,
            "difficulty": hero.difficulty,
            "description": hero.description
        }
        for hero in heroes
    ]


@router.get("/api/heroes/{hero_id}")
def get_hero(hero_id: int, db: Session = Depends(get_db)):
    hero = db.query(Hero).filter(Hero.id == hero_id).first()
    if not hero:
        raise HTTPException(status_code=404, detail="Герой не найден")

    return {
        "id": hero.id,
        "name": hero.name,
        "role": hero.role.name if hero.role else None,
        "difficulty": hero.difficulty,
        "description": hero.description
    }


@router.post("/api/heroes")
def create_hero(payload: dict, db: Session = Depends(get_db)):
    role_name = payload.get("role")
    if not role_name:
        raise HTTPException(status_code=400, detail="Поле role обязательно")

    role = db.query(Role).filter(Role.name == role_name).first()
    if not role:
        role = Role(name=role_name)
        db.add(role)
        db.commit()
        db.refresh(role)

    hero = Hero(
        name=payload["name"],
        role_id=role.id,
        difficulty=payload["difficulty"],
        description=payload["description"]
    )
    db.add(hero)
    db.commit()
    db.refresh(hero)

    return {
        "message": "Герой добавлен",
        "hero": {
            "id": hero.id,
            "name": hero.name,
            "role": role.name,
            "difficulty": hero.difficulty,
            "description": hero.description
        }
    }


@router.put("/api/heroes/{hero_id}")
def update_hero(hero_id: int, payload: dict, db: Session = Depends(get_db)):
    hero = db.query(Hero).filter(Hero.id == hero_id).first()
    if not hero:
        raise HTTPException(status_code=404, detail="Герой не найден")

    role_name = payload.get("role")
    if not role_name:
        raise HTTPException(status_code=400, detail="Поле role обязательно")

    role = db.query(Role).filter(Role.name == role_name).first()
    if not role:
        role = Role(name=role_name)
        db.add(role)
        db.commit()
        db.refresh(role)

    hero.name = payload["name"]
    hero.role_id = role.id
    hero.difficulty = payload["difficulty"]
    hero.description = payload["description"]

    db.commit()
    db.refresh(hero)

    return {"message": "Герой обновлён"}


@router.delete("/api/heroes/{hero_id}")
def delete_hero(hero_id: int, db: Session = Depends(get_db)):
    hero = db.query(Hero).filter(Hero.id == hero_id).first()
    if not hero:
        raise HTTPException(status_code=404, detail="Герой не найден")

    db.delete(hero)
    db.commit()
    return {"message": "Герой удалён"}


@router.get("/api/news")
def get_news(db: Session = Depends(get_db)):
    news_list = db.query(News).all()
    return [
        {
            "id": item.id,
            "title": item.title,
            "content": item.content,
            "tag": item.tag
        }
        for item in news_list
    ]