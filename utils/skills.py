# Mandatory Skills (High Priority)
mandatory_skills = [
    "python", "tensorflow", "pytorch", "scikit-learn",
    "machine learning", "deep learning", "llm",
    "langchain", "rag", "vector embeddings",
    "sql", "aws", "gcp", "azure", "docker", "git"
]

# Nice-to-Have Skills (Bonus Points)
nice_to_have_skills = [
    "fastapi", "django", "flask", "mlflow",
    "airflow", "kafka", "kubernetes", "graphql", "mlops"
]

def extract_skills(text, skill_list):
    """Text ke andar se given skill list mein se kaunsi skills maujood hain, wo dhundta hai."""
    text_lower = text.lower()
    found = [skill for skill in skill_list if skill in text_lower]
    return found

def calculate_skill_score(resume_text):
    """Mandatory aur nice-to-have skills ka alag alag score nikalta hai."""
    found_mandatory = extract_skills(resume_text, mandatory_skills)
    found_nice = extract_skills(resume_text, nice_to_have_skills)

    mandatory_score = (len(found_mandatory) / len(mandatory_skills)) * 100
    nice_score = (len(found_nice) / len(nice_to_have_skills)) * 100

    missing_mandatory = [s for s in mandatory_skills if s not in found_mandatory]
    missing_nice = [s for s in nice_to_have_skills if s not in found_nice]

    return {
        "found_mandatory": found_mandatory,
        "missing_mandatory": missing_mandatory,
        "mandatory_score": round(mandatory_score, 2),
        "found_nice": found_nice,
        "missing_nice": missing_nice,
        "nice_score": round(nice_score, 2)
    }