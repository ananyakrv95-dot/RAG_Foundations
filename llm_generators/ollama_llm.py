from llama_index.core import PromptTemplate
from llama_index.llms.ollama import Ollama

def create_llm(model_name: str = "llama3.2:3b"):
    return Ollama(model=model_name, request_timeout=120.0,)

def generate_answer_from_context(question: str, context_chunks: list[str], llm,) -> str:


    template = """Context information is below.:
    --------------------------------------------
    {context_str}
    --------------------------------------------
    Given the context information above I want you to think
    step by step to answer the query in a crisp manner,
    incase you don't know the answer say 'I don't know!'

    Query: {query_str}
    Answer: """


    prompt_template = PromptTemplate(template)

    joined_context = "\n\n".join(context_chunks)

    final_prompt = prompt_template.format(
        context_str=joined_context,
        query_str=question
    )


    response = llm.complete(final_prompt)


    return response.text
