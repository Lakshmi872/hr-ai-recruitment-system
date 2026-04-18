# main.py

# -------- ATS MODULE --------
def parse_resume(text):
    return {
        "skills": ["python", "sql"],
        "experience": 2,
        "email": "candidate@gmail.com"
    }

def calculate_score(resume, jd):
    score = 0
    if "python" in resume["skills"]:
        score += 50
    if resume["experience"] >= jd["min_experience"]:
        score += 50
    return score


# -------- INTERVIEW MODULE --------
import random

question_bank = {
    "python": {
        "junior": [
            "What is Python?",
            "What are lists in Python?"
        ]
    }
}

def generate_question():
    return random.choice(question_bank["python"]["junior"])

def evaluate_answer(answer):
    if "python" in answer.lower():
        return 8, "Good answer"
    return 4, "Needs improvement"


# -------- RUN PIPELINE --------
def run_pipeline():
    resume_text = "Python SQL 2 years"
    
    parsed = parse_resume(resume_text)
    
    jd = {"skills": ["python"], "min_experience": 2}
    
    score = calculate_score(parsed, jd)
    
    print("ATS Score:", score)
    
    if score >= 80:
        print("\n--- Interview Round ---")
        
        q = generate_question()
        print("Question:", q)
        
        ans = input("Your Answer: ")
        
        s, f = evaluate_answer(ans)
        
        print("Score:", s)
        print("Feedback:", f)
    else:
        print("Rejected")


if __name__ == "__main__":
    run_pipeline()