from llama_index.core import PromptTemplate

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


    return(response)
