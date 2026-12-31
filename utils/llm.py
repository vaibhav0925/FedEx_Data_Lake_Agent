import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()



class llm_picker():

    def __init__(self):
        pass

    def agentic_llm(self):
        llm = ChatOpenAI(
            #model = "google/gemma-4-26b-a4b-it:free",
            model = "openrouter/free",
            api_key=os.environ["OPENROUTER_API_KEY"],
            base_url="https://openrouter.ai/api/v1",
        )

        return llm


if __name__ == "__main__":
    obj = llm_picker()
    llm_instance = obj.agentic_llm()
    print(llm_instance.invoke("Hello how are you tell me model name"))