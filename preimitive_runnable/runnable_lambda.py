# User input topic is used to generate a joke and then explain it.
# This time we will be printing number of words in joke. To show the power of lambda runnable.
# Overall Flow: 
#                          | -> Passthrough runnable -> joke   |
#  Prompt -> LLM -> Parser |                                   |  -> output
#                          | -> runnable lambda -> words_count |

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableSequence, RunnablePassthrough, RunnableLambda

from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(repo_id="mistralai/Mistral-7B-Instruct-v0.2", task="text-generation")
model = ChatHuggingFace(llm=llm)  # Initialize the HuggingFace Chat Model.

parser = StrOutputParser()

prompt1 = PromptTemplate(
    input_variables=["topic"],  
    template="Write a joke about {topic}.")


joke_gen_chain = RunnableSequence(
        prompt1,
        model,
        parser,
)

def words_count(joke: str) -> int:
    return len(joke.split())

runnable_lambda_words_count = RunnableLambda(words_count)

#Clean way
# parallel_chain = RunnableParallel({
#    'joke': RunnablePassthrough(),
#    'word_count': runnable_lambda_words_count
# })

# Quick 
parallel_chain = RunnableParallel({
   'joke': RunnablePassthrough(),
   'word_count': RunnableLambda(lambda joke: len(joke.split()))
})

# Full chain: Generate joke first, then process it in parallel
#final_chain = joke_gen_chain | parallel_chain
# Similarly can be written as:
final_chain = RunnableSequence(
    joke_gen_chain,
    parallel_chain
)

# Quick way to print final output
# print(final_chain.invoke({"topic": "AI"}))

# Nicer way to print final output
output = final_chain.invoke({"topic": "AI"})

result = """ {} \n word count - {}""".format(
    output['joke'],
    output['word_count']
)   

print(result)