from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableSequence

from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(repo_id="mistralai/Mistral-7B-Instruct-v0.2", task="text-generation")
model = ChatHuggingFace(llm=llm)  # Initialize the HuggingFace Chat Model.

parser = StrOutputParser()

prompt1 = PromptTemplate(
    input_variables=["topic"],  
    template="Generate a tweet about {topic}.")

prompt2 = PromptTemplate(
    input_variables=["topic"],  
    template="Generate a linkedin post about {topic}.")

# Create a RunnableSequence that chains the prompt, model, parser, prompt2, model, and parser.
parallel_chain = RunnableParallel({
   'tweet': RunnableSequence(
        prompt1, model, parser
    ),
'   linkedin_post': RunnableSequence(
        prompt2, model, parser
    )
})

print(parallel_chain.invoke({"topic": "AI"}))