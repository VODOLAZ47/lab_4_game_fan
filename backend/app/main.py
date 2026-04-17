from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from backend.app.database import Base, engine, SessionLocal
from backend.app.models import Role, Hero, News
from backend.app.routes import router

app = FastAPI(title="Deadlock Backend API")

origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:8080",
    "http://localhost:8080",
    "null",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def seed_data():
    db: Session = SessionLocal()

    if db.query(Role).count() == 0:
        roles = [
            Role(name="Initiator"),
            Role(name="Control"),
            Role(name="Assassin"),
            Role(name="Caster")
        ]
        db.add_all(roles)
        db.commit()

    if db.query(Hero).count() == 0:
        initiator = db.query(Role).filter(Role.name == "Initiator").first()
        control = db.query(Role).filter(Role.name == "Control").first()
        assassin = db.query(Role).filter(Role.name == "Assassin").first()
        caster = db.query(Role).filter(Role.name == "Caster").first()

        heroes = [
            Hero(name="Abrams", role_id=initiator.id, difficulty="Medium", description="Тяжёлый герой ближнего давления и инициации боя."),
            Hero(name="Dynamo", role_id=control.id, difficulty="Medium", description="Герой контроля пространства и координации командной игры."),
            Hero(name="Wraith", role_id=assassin.id, difficulty="High", description="Мобильный герой для давления и быстрого устранения целей."),
            Hero(name="Seven", role_id=caster.id, difficulty="Medium", description="Герой способностей и контроля темпа сражения.")
        ]
        db.add_all(heroes)
        db.commit()

    if db.query(News).count() == 0:
        news_items = [
            News(title="Локальный backend запущен", content="FastAPI и SQLite успешно работают без Docker.", tag="local"),
            News(title="Следующий этап", content="Frontend будет получать данные через fetch API.", tag="next")
        ]
        db.add_all(news_items)
        db.commit()

    db.close()


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    seed_data()


app.include_router(router)