from langchain_core.runnables import RunnableLambda

def words_count(joke: str) -> int:
    return len(joke.split())

runnable_lambda_words_count = RunnableLambda(words_count)

print(runnable_lambda_words_count.invoke( "Why did the AI cross the road? To get to the other neural network!" ))
