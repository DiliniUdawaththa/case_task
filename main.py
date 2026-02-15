from fastapi import FastAPI, Depends
from database import Base, engine, SessionLocal
from models import Case
from sqlalchemy.orm import Session
from schemas import CaseCreate
from chatbot import ask_llm

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    
    try:
        yield db
    finally:
        db.close()
        
@app.on_event("startup")
def data_seed():
    db = SessionLocal()
    if db.query(Case).count() == 0:
        cases = [
                Case(name= "Jonathan Lim", description= "A 28-year-old software engineer who is experiencing intense anxiety during team meetings and is struggling to speak up, fearing judgment from colleagues."),
                Case(name= "Angela Paolo", description= "A 42-year-old teacher who is coping with the recent loss of a parent and is finding it difficult to concentrate on work and daily responsibilities."),
                Case(name= "Xu Yaoming", description= "A 16-year-old high school student who is feeling overwhelmed by academic pressure and is struggling to balance schoolwork, extracurriculars, and personal time.")
        ]
        db.add_all(cases)
        db.commit()
            
    db.close()
    
@app.get("/cases")
def get_cases(db: Session = Depends(get_db)):
    return db.query(Case).all()

@app.post("/cases")
def create_case(case: CaseCreate, db: Session = Depends(get_db)):
    new_case = Case(name=case.name, description=case.description)
    db.add(new_case)
    db.commit()
    return new_case

@app.post("/ask")
def ask(question: str, db: Session = Depends(get_db)):
    cases = db.query(Case).all()
    context = "\n".join([f"{c.name}: {c.description}" for c in cases])
    
    answer = ask_llm(question, context)
    
    return {"response: ": answer}