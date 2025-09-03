import os
from langchain.llms import Cohere
from langchain import PromptTemplate, LLMChain


def create_search_query(text):
    # Get Cohere API key from environment
    cohere_api_key = os.environ.get("COHERE_API_KEY")
    if not cohere_api_key:
        raise ValueError("COHERE_API_KEY environment variable not set")

    # Initialise model
    llm = Cohere(cohere_api_key=cohere_api_key,
                 model='command-xlarge-beta', temperature=1.2, max_tokens=100, stop=['\n\n'])

    # create the template string
    template = """Instructions:\nCreate a search query for the text to get relevant images.\n\nText: Quantum computing is a multidisciplinary field comprising aspects of computer science, physics, and mathematics that utilizes quantum mechanics to solve complex problems faster than on classical computers.\nSearch Query: Quantum Computing\n\nText: {text}\nSearch Query:"""

    # create prompt
    prompt = PromptTemplate(template=template, input_variables=["text"])

    # Create and run the llm chain
    llm_chain = LLMChain(prompt=prompt, llm=llm)
    response = llm_chain.run(text=text).replace('\n', "")

    return response
