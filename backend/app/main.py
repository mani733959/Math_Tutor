from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from . import solver, ai_helper, models, database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# CORS (React connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

class SolveRequest(BaseModel):
    question: str

@app.get("/")
def root():
    return {"message": "Math Tutor API Running"}

@app.post("/solve")
def solve_math(request: SolveRequest, db: Session = Depends(get_db)):
    answer = solver.solve_expression(request.question)
    
    if answer.startswith("Error:"):
        explanation = "Unable to solve the expression. Please check the syntax."
    else:
        explanation = ai_helper.explain_solution(request.question, answer)
        record = models.MathHistory(question=request.question, answer=answer)
        db.add(record)
        db.commit()

    return {
        "question": request.question,
        "answer": answer,
        "explanation": explanation
    }

@app.get("/history")
def history(db: Session = Depends(get_db)):
    return db.query(models.MathHistory).all()