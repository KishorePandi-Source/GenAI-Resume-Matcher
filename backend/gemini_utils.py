import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_embeddings(text):
    print("Generating embeddings...")
    print("Text length: ",len(text))
    print("Text preview: ",text[:100]) ##Prints first 100 characters of text
    response = genai.embed_content(
        model = "model/embedding-001",
        context = text
    )
    return response["embedding"]

def analyze_resume(resume, job_description):
    #model = genai.GenerativeModel("gemini-pro")
    #print(list(genai.list_models()))
    model = genai.GenerativeModel("model/gemini-flash-lite-latest")

    prompt = f"""
    be best resume checker, matcher and improvizer and 
    compare the following resume with job description

    Resume: 
    {resume}
    Job_description:
    {job_description}

    Give:
    1. Key Strengths
    2. Missing Skills
    3. Improvement Suggestions.
    """
    response = model.generate_content(prompt)
    return response.text