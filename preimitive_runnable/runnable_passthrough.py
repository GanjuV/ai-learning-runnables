from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableSequence, RunnablePassthrough

from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(repo_id="mistralai/Mistral-7B-Instruct-v0.2", task="text-generation")
model = ChatHuggingFace(llm=llm)  # Initialize the HuggingFace Chat Model.

parser = StrOutputParser()

prompt1 = PromptTemplate(
    input_variables=["topic"],  
    template="Write a joke about {topic}.")

prompt2 = PromptTemplate(
    input_variables=["text"],  
    template="Explain the following joke - {text}.")

joke_gen_chain = RunnableSequence(
        prompt1,
        model,
        parser,
)
# Crate a Runnable Parallel that runs the joke generation and explanation in parallel.
parallel_chain = RunnableParallel({
   'joke': RunnablePassthrough(    ),
'   explanation': RunnableSequence(
        prompt2, model, parser
    )
})

final_chain = RunnableSequence(
    joke_gen_chain,
    parallel_chain
)

print(final_chain.invoke({"topic": "AI"}))