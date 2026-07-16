from langchain_ollama import ChatOllama
from utils.embeddings import get_matching_score
from utils.skills import calculate_skill_score

# LLM ek hi baar initialize hota hai
llm = ChatOllama(model="llama3.2", temperature=0.3)

def calculate_final_ats_score(resume_text, jd_text):
    semantic_score = get_matching_score(resume_text, jd_text)
    skill_result = calculate_skill_score(resume_text)

    final_score = (
        (semantic_score * 0.50) +
        (skill_result["mandatory_score"] * 0.35) +
        (skill_result["nice_score"] * 0.15)
    )

    return {
        "semantic_score": semantic_score,
        "skill_result": skill_result,
        "final_ats_score": round(final_score, 2)
    }


def generate_analysis(resume_text, jd_text, score_data):
    missing_mandatory = ", ".join(score_data["skill_result"]["missing_mandatory"]) or "None"
    missing_nice = ", ".join(score_data["skill_result"]["missing_nice"]) or "None"

    prompt = f"""
    You are an ATS resume analyzer.

    ATS Score: {score_data['final_ats_score']}%
    Missing Mandatory Skills: {missing_mandatory}
    Missing Nice-to-Have Skills: {missing_nice}

    Resume:
    {resume_text}

    Job Description:
    {jd_text}

    Give a short, practical response with:
    1. A 2-line resume summary
    2. 3 improvement suggestions based on missing skills
    3. 3 relevant interview questions
    """
    response = llm.invoke(prompt)
    return response.content