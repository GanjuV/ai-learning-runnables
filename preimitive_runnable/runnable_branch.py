# You are receiving email from customer and you need to process email differently 
# Example : 
# If it is a complaint then you need to escalate it to support team
# If its a refund request then you need send it to database team
# If its a general query then chat bot will handle it.

# Overall Flow:  Example 1:
#                                                          | -> Complain          |
# Email/topic -> Prompt -> LLM -> parse -> Runnable branch | -> Refund request    |  -> output
#                                                          | -> General.          |

# But we are doing this approach
#                                                    | -> Feedback less than 200 words       | -> print
# topic -> Prompt -> LLM -> parse -> Runnable branch | -> Feedback greater than 200 words    |  -> LLM -> Summary
#

from typing_extensions import final
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda,  RunnablePassthrough

from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(repo_id="mistralai/Mistral-7B-Instruct-v0.2", task="text-generation")
model = ChatHuggingFace(llm=llm)  # Initialize the HuggingFace Chat Model.

parser = StrOutputParser()

prompt1 = PromptTemplate(
    input_variables=["topic"],  
    template="Write a detailed report on {topic} ")

prompt2 = PromptTemplate(
    input_variables=["text"],  
    template="Summarise the following text in 3 lines \n {text} ")

chain_report_generation = prompt1 | model | parser

branch_chain = RunnableBranch(
    (lambda x: len(x.split()) > 200, prompt2 | model | parser),  # Long feedback: summarize
    RunnablePassthrough()  # Default: pass through as-is
)  

final_chain = chain_report_generation | branch_chain

print(final_chain.invoke({"topic": "AI"}))