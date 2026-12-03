# AI Shopping Assistant

A simple AI shopping assistant built with Streamlit, LangChain, and Groq Cloud. I set up a custom database containing home shopping products, ratings, and written customer reviews. Using the Groq LLM API and a clean Streamlit interface, users can easily search for products by name, check ratings, and place orders directly through the app.

## Features
- Search products by name, rating, and customer reviews
- Ask questions and get recommendations powered by Groq Cloud LLM
- Place orders directly through the Streamlit interface
- Custom database setup for storing home shopping data and reviews

## Tech Stack
- **Frontend:** Streamlit
- **AI & Agent Framework:** LangChain, Groq Cloud API (`langchain-groq`)
- **Language:** Python 3.12

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Abhillaahsh/project_shopping_agent
   cd project_shopping_agent
   ```

2. **Create a virtual environment & install dependencies**
   ```bash
   python3.12 -m venv venv
   source venv/bin/activate
   pip install .
   ```

3. **Configure your API key**
   Create a `.env` file in the root folder and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Run the application**
   ```bash
   python -m streamlit run app.py
   ```
