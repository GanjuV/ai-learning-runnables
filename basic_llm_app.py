# Answer the question after reading the PDF file.

from langchain_huggingface import HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
# from langchain.schema.runnable import RunnableParallel

load_dotenv()  # Load environment variables from .env file

llm = HuggingFaceEndpoint(
    repo_id="mistralai/Mistral-7B-Instruct-v0.2",
    task="text-generation",
    temperature=0.7,
)

prompt = PromptTemplate(
    input_variables=["topic"],
    template="Provide a detailed explanation about {topic}.",
)

topic = input("Enter a topic you want to learn about: ")    

formated_prompt = prompt.format(topic=topic)

blog_title = llm.invoke(formated_prompt)

print(f"Generated Blog Title: {blog_title}")