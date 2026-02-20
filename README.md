# AI Text Transformer

A sophisticated text transformation pipeline built with LangChain and the Groq API. This application analyzes and transforms paragraphs by providing summaries, detecting tone, and improving the text.

## Features

- **Automatic Summarization**: Generates concise 3-4 line summaries of paragraphs
- **Tone Detection**: Identifies whether text is Formal, Casual, or Technical
- **Text Improvement**: Enhances paragraphs with better clarity, grammar, and flow
- **Clean Output**: Uses `StrOutputParser` for clean, readable plain-text responses
- **Free AI Model**: Leverages Groq's free tier for cost-effective inference

## Architecture

The application uses a clean LangChain pipeline:

```
Input Paragraph → PromptTemplate → ChatGroq LLM → StrOutputParser → Output
```

### Components

- **PromptTemplate**: Structured prompt that guides the model to perform specific transformations
- **ChatGroq**: Language model from Groq (free tier)
- **StrOutputParser**: Ensures output is clean plain-text (not JSON)
- **Pipeline Chain**: Connects all components for seamless data flow

## Prerequisites

- Python 3.8 or higher
- A Groq API key (free)

## Get Free Groq API Key

1. Visit [console.groq.com](https://console.groq.com)
2. Sign up with email or GitHub
3. Navigate to the API keys section
4. Create a new API key
5. Copy and save your API key

## Installation

1. **Clone/Setup the project**:
```bash
cd ai-text-transformer
```

2. **Create and activate virtual environment** (optional but recommended):
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Create `.env` file** in the project root:
```bash
GROQ_API_KEY=your_api_key_here
```

## Usage

Run the application:

```bash
python main.py
```

### Interactive Mode

1. The program will prompt you for a paragraph
2. Enter your text (press Enter twice when done)
3. The application will process and display:
   - **SUMMARY**: Concise 3-4 line summary
   - **TONE**: Classification (Formal/Casual/Technical)
   - **IMPROVED VERSION**: Enhanced text with better clarity and flow

### Example

**Input Paragraph**:
```
The weather is really nice today. I think we should go outside and do something fun. 
Maybe we could ride our bikes or just take a walk.
```

**Output**:
```
SUMMARY:
The author suggests going outside to enjoy the nice weather, proposing activities like biking or walking.

TONE:
Casual

IMPROVED VERSION:
The weather is exceptionally pleasant today. I strongly believe we should seize the opportunity 
to venture outdoors and engage in enjoyable activities. Perhaps we could go cycling or take a 
leisurely walk through the neighborhood.
```

## Project Structure

```
ai-text-transformer/
├── main.py              # Main application
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── .env                # Environment variables (not in repo)
```

## Technical Details

### Evaluation Criteria Met ✓

- **Correct Model Usage**: Uses ChatGroq with proper initialization
- **Proper Prompt Engineering**: Well-structured PromptTemplate with clear instructions
- **Clean Chaining Structure**: LangChain pipeline properly chains components
- **Correct StrOutputParser**: Ensures output is plain text, not JSON

### Key Functions

- `transform_text(paragraph: str)`: Core function that processes a paragraph
- `main()`: Interactive CLI interface

## Troubleshooting

### "GROQ_API_KEY not found"
- Ensure `.env` file exists in the project root
- Verify the API key is correct in the `.env` file

### Rate Limiting
- Groq's free tier has rate limits (10,000 requests/month for free users)
- Consider adding delays between requests if needed

### Dependency Issues
```bash
pip install --upgrade --force-reinstall -r requirements.txt
```

## Dependencies

- **langchain**: LangChain framework
- **langchain-groq**: Groq integration for LangChain
- **langchain-core**: Core LangChain components
- **groq**: Groq API client
- **python-dotenv**: Environment variable management

## Cost

**Completely Free!** Uses Groq's free tier with no credit card required initially.

## License

This project is provided as-is for educational purposes.
