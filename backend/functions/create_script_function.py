import os
from langchain.llms import Cohere
from langchain import PromptTemplate, LLMChain


def create_script(topic_name, level_of_explanation, age, creativity_level, humour_level):

    age = str(age)

    beginner = "Explain this in a simple and easy to understand way for beginners. Help them understand the intuition, logic and importance of it."

    intermediate = "Explain the topic with a bit more complexity and depth, assuming the reader has some prior knowledge and understanding. The script must be very long and detailed."

    advanced = "Delve into intricate details of the topic and explain it in depth. The reader has a solid foundation and is familiar with the intermediate concepts. Include more technical language, mathematical formulas, or advanced examples to provide a comprehensive understanding of the topic. Be extremely detailed and the script must be very long."

    level_string = beginner if level_of_explanation == 'beginner' else intermediate if creativity_level == 'intermediate' else advanced

    creativity_string = "" if creativity_level < 4 else "Be Creative while explaining the concepts to make it easier to understand." if creativity_level < 7 else "Be creative while explaining the concepts to make it easier to understand, include creative analogies while explaining."

    humour_string = "" if humour_level < 4 else "Be a little humorous while explaining the concepts." if humour_level < 7 else "Be funny and add jokes while explaining the concepts to make it more fun to learn."

    # Get Cohere API key from environment
    cohere_api_key = os.environ.get("COHERE_API_KEY")
    if not cohere_api_key:
        raise ValueError("COHERE_API_KEY environment variable not set")

    # Initialise model
    llm = Cohere(cohere_api_key=cohere_api_key,
                 model='command', temperature=1.2, max_tokens=1700)

    # create the template string
    template = """Instructions:\nCreate a script for a self contained video about {topic_name} such that a {age} year old can understand. Explain the key concepts. {level_string} {creativity_string} {humour_string} It should be in first person. Be cheerful and happy while explaining. The Youtube channel is Alystria.\n"""

    # create prompt
    prompt = PromptTemplate(template=template, input_variables=[
                            "topic_name", "age", "level_string", "creativity_string", "humour_string"])

    # print(prompt.format(topic_name=topic_name , age=age , creativity_string=creativity_string , humour_string=humour_string, level_string=level_string))

    # Create and run the llm chain
    llm_chain = LLMChain(prompt=prompt, llm=llm)
    response = llm_chain.run(topic_name=topic_name, age=age, creativity_string=creativity_string,
                             humour_string=humour_string, level_string=level_string)

    return response
