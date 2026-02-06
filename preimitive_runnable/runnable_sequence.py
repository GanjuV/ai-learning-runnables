from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(repo_id="mistralai/Mistral-7B-Instruct-v0.2", task="text-generation")
model = ChatHuggingFace(llm=llm)  # Initialize the HuggingFace Chat Model.

parser = StrOutputParser()

prompt = PromptTemplate(
    input_variables=["topic"],  
    template="Write a joke about {topic}.")

prompt2 = PromptTemplate(
    input_variables=["text"],  
    template="Explain the following joke: {text}.")

# Create a RunnableSequence that chains the prompt, model, parser, prompt2, model, and parser.
chain = RunnableSequence(
        prompt,
        model,
        parser,
        prompt2,
        model,
        parser,
)

print(chain.invoke({"topic": "chickens"}))