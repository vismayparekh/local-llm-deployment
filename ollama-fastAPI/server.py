from fastapi import FastAPI, Body
from ollama import Client 


app = FastAPI() # This line creates an instance of the FastAPI class, which is the main application object that will handle incoming requests and route them to the appropriate endpoints.

client = Client(
    host="http://localhost:11434"
) # This line creates an instance of the Client class from the ollama library, which is likely used to interact with some external service or API.


@app.get("/")   # This is the root endpoint of the API. When accessed, it will return a JSON response with a greeting message.
def read_root():
    return {"Hello": "World"}


@app.post("/chat") # This line defines a new endpoint for the API that listens for POST requests at the "/chat" path. When a request is made to this endpoint, the chat function will be executed.
def chat(
        message: str = Body(..., description="The message to send to the chat model")
):
    response = client.chat(
        model="gemma:2b",
        messages=[{"role": "user", "content": message}]
    )
    return {"response": response.message.content} # This function defines an endpoint for a chat API. It takes a message as input, sends it to a chat model using the client instance, and returns the response from the model in a JSON format.