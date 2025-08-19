import os
from dotenv import load_dotenv
from langchain_openai import OpenAI
from langchain.chains import LLMChain
from prompts import bullet_prompt, paragraph_prompt, qa_prompt

load_dotenv()
llm = OpenAI(temperature=0.3, openai_api_key=os.getenv("OPENAI_API_KEY"))

def summarize_text(text, style="bullet"):
    if style == "bullet":
        chain = LLMChain(llm=llm, prompt=bullet_prompt)
    elif style == "paragraph":
        chain = LLMChain(llm=llm, prompt=paragraph_prompt)
    elif style == "qa":
        chain = LLMChain(llm=llm, prompt=qa_prompt)
    else:
        return "Invalid summary style"
    return chain.run(text=text)
