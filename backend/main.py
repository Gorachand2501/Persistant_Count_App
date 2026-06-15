from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

DATABASE_URL = "postgresql://gora@localhost:5432/counter_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# DB Model
class Counter(Base):
    __tablename__ = "counter"
    id = Column(Integer, primary_key=True, index=True)
    result = Column(Integer, default=0)

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Enable frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_counter_row(db: Session):
    row = db.query(Counter).first()
    if not row:
        row = Counter(result=0)
        db.add(row)
        db.commit()
        db.refresh(row)
    return row

# API Endpoints
@app.get("/api/result")
def get_result(db: Session = Depends(get_db)):
    counter = get_counter_row(db)
    return {"result": counter.result}

@app.post("/api/add")
def add_number(payload: dict, db: Session = Depends(get_db)):
    number_to_add = payload.get("number", 0)
    counter = get_counter_row(db)
    
    counter.result += number_to_add
    db.commit()
    db.refresh(counter)
    
    return {"result": counter.result}