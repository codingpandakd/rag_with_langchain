# LangChain Conceptual Guide Demo

This project demonstrates how to use the LangChain framework to process and query conceptual documentation using text loaders, text splitters, embeddings, and vector stores.

## Features

- Loads and splits a conceptual guide from `file.txt`
- Embeds document chunks using HuggingFace models
- Stores and retrieves document vectors with FAISS
- Answers queries about LangChain concepts

## Setup

1. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
2. Set up environment variables:

Edit .env with your API keys if needed.
3. Run the script:
python main.py

## Files
main.py — Main script for loading, splitting, embedding, and querying the conceptual guide.
file.txt — The conceptual guide content.
.env — Environment variables for API keys.
requirements.txt — Python dependencies.

## Example Query
The script demonstrates querying:
what are the components in langchain?

## License
MIT License