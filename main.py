"""
AI Text Transformer - Transforms paragraphs using LangChain and StrOutputParser
Uses Groq's free API for language model inference
"""

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize the language model (Groq - free tier)
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.3,
    groq_api_key=os.environ.get("GROQ_API_KEY"),
)

# Create the prompt template for text transformation
prompt_template = PromptTemplate(
    input_variables=["paragraph"],
    template="""Analyze and transform the following paragraph:

PARAGRAPH:
{paragraph}

Please provide the following in plain text format (no JSON):

SUMMARY (3-4 lines):
[Provide a concise summary of the main points]

TONE:
[Identify whether the tone is: Formal, Casual, or Technical]

IMPROVED VERSION:
[Provide an enhanced version of the paragraph with better clarity, grammar, and flow]

---END OF RESPONSE---"""
)

# Create the output parser
output_parser = StrOutputParser()

# Chain the components together
chain = prompt_template | llm | output_parser


def transform_text(paragraph: str) -> str:
    """
    Transform a paragraph using the AI Text Transformer pipeline.
    
    Args:
        paragraph (str): The input paragraph to transform
        
    Returns:
        str: The transformation result with summary, tone, and improved version
    """
    result = chain.invoke({"paragraph": paragraph})
    return result


def main():
    """Main function to run the AI Text Transformer"""
    print("=" * 60)
    print("AI Text Transformer - Powered by LangChain & Groq")
    print("=" * 60)
    print("\nEnter a paragraph to transform (press Enter twice to submit):\n")
    
    # Get multi-line input from user
    lines = []
    empty_line_count = 0
    
    while True:
        line = input()
        if line == "":
            empty_line_count += 1
            if empty_line_count == 2:
                break
        else:
            empty_line_count = 0
            lines.append(line)
    
    paragraph = "\n".join(lines)
    
    if not paragraph.strip():
        print("\nNo paragraph provided. Exiting.")
        return
    
    print("\n" + "=" * 60)
    print("Processing your paragraph...")
    print("=" * 60 + "\n")
    
    # Transform the text
    result = transform_text(paragraph)
    
    print("RESULT:")
    print("-" * 60)
    print(result)
    print("-" * 60)


if __name__ == "__main__":
    main()
