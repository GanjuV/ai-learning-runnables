from abc import ABC, abstractmethod
from http.client import responses
import random


class Runnable(ABC):
    @abstractmethod
    def invoke(self, input_data):
        pass
    
# A mock LLM class to simulate LLM behavior
class NakliLLM(Runnable):
    def __init__(self):
      print("LLM created")

    def predict(self, prompt):
      responses = [
          "This is a detailed explanation about Delhi.",
          "Here is what you need to know about Delhi.",
          "An in-depth look into Delhi follows.",
      ]
      print("Predict going to be depricated, use invoke instead")
      return {'response': random.choice(responses)}

    def invoke(self, prompt):
      responses = [
          "This is a detailed explanation about Delhi.",
          "Here is what you need to know about Delhi.",
          "An in-depth look into Delhi follows.",
      ]
      return {'response': random.choice(responses)}
    
# A mock PromptTemplate class to simulate prompt formatting
class NakliPromptTemplate(Runnable):
    def __init__(self, input_variables, template):
        self.input_variables = input_variables
        self.template = template

    def format(self, input_dict):
        print("Format going to be depricated, use invoke instead")
        return self.template.format(**input_dict)
    
    def invoke(self, input_variables):
        return self.template.format(**input_variables)
    
# A mock StrOutputParser class to simulate output parsing
class NakliStrOutputParser(Runnable):
    def __init__(self):
      pass

    def invoke(self, input_data):
        return input_data['response']

# A mock RunnableConnector class to chain runnables
class RunnableConnector(Runnable):
    def __init__(self, runnable_list):
        self.runnable_list = runnable_list

    def invoke(self, input_data):
        intermediate_output = input_data
        for runnable in self.runnable_list:
            intermediate_output = runnable.invoke(intermediate_output)
        
        return intermediate_output
    
llm = NakliLLM()
template = NakliPromptTemplate(
    input_variables=["topic", "length"],
    template='Write a {length} blog post about {topic}.',
)
parser = NakliStrOutputParser()
chain = RunnableConnector([template, llm, parser])

result =chain.invoke({"topic": "Delhi", "length": "long"})
print(result)