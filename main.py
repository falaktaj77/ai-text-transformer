from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


llm = OllamaLLM(model="phi3")


prompt = PromptTemplate(
    input_variables=["text"],
    template="""
You are an AI text assistant.

Given the paragraph below, perform the following tasks:

1. Provide a short summary in 3–4 lines.
2. Detect the tone of the paragraph (Formal, Casual, or Technical).
3. Rewrite the paragraph with improved clarity and quality.

Paragraph:
{text}

Return the output in plain text with clear headings.
"""
)


output_parser = StrOutputParser()


chain = prompt | llm | output_parser


input_text = input("Enter a paragraph:\n\n")


result = chain.invoke({"text": input_text})


print("\n--- AI Text Transformer Output ---\n")
print(result)
