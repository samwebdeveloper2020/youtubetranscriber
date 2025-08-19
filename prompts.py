from langchain.prompts import PromptTemplate

bullet_prompt = PromptTemplate.from_template("""
Summarize the following transcript into concise bullet points:
{text}
""")

paragraph_prompt = PromptTemplate.from_template("""
Write a detailed paragraph summary of the following transcript:
{text}
""")

qa_prompt = PromptTemplate.from_template("""
Generate a Q&A style summary from this transcript:
{text}
""")