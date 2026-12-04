# AI Shopping Assistant

An agentic shopping assistant built with [Streamlit](https://streamlit.io/) and [LangChain](https://python.langchain.com/). It searches a local SQLite catalog, compares customer ratings, remembers shopping preferences, supports confirmed checkouts, displays order history, and recommends products from uploaded images.

## Highlights

- Search products by name, category, description, price, and organic status
- Rank catalog matches using customer-review ratings
- Save a maximum budget and organic/non-organic preference
- Review and confirm an order before checkout
- View locally stored order history
- Upload a product image for visual product identification and catalog matching
- Redirect unrelated conversation away from shopping topics

## How It Works

The Streamlit app sends chat messages to a LangChain agent backed by Groq models. The agent uses registered tools to:

1. Search the SQLite product catalog.
2. Retrieve ratings from the review table.
3. Read or update saved user preferences.
4. Add an order only after explicit confirmation.
5. Analyze uploaded images with a vision model.

The app does not process payments or place external purchases. Checkout creates a demonstration order in `store.db`.

## Requirements

- Python 3.12 or newer
- A Groq API key
- `uv` or `pip`

## Quick Start

### 1. Clone the repository

```bash
git clone < https://github.com/Abhillaahsh/project_shopping_agent >
cd project_shopping_agent
```

### 2. Create a virtual environment

Using `uv`:

```bash
uv sync
```

Using `venv` and `pip`:

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

### 3. Configure Groq

Create a `.env` file in the project root:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Get an API key from [Groq Console](https://console.groq.com/). The `.env` file is ignored by Git and must not be committed.

### 4. Initialize the catalog

```bash
python setup_db.py
```

This creates `store.db` if it does not exist and seeds products and reviews. The file is intentionally local and ignored by Git.

### 5. Start the app

```bash
streamlit run app.py
```

Open the URL shown by Streamlit, typically `http://localhost:8501`.

## Example Conversations

```text
I want organic honey under $20 with a 4.5+ rating
Show me organic coffee
Save my preference to only find organic products
Remember that I never want to spend more than $15
What have I ordered?
Yes, place the order
```

For image search, upload a JPG, JPEG, PNG, or WebP image in the sidebar and select **Find similar products**.

## Checkout Flow

The assistant presents matching products with a product ID and asks for confirmation. It only calls the checkout tool after the user explicitly confirms a listed product.

Example:

```text
User: Show me organic honey under $20
Assistant: #1. Organic Raw Honey (ID:1) - $14.99 - 4.62 stars - organic
User: Yes
Assistant: Order #<id> confirmed...
```

If the user requests more than one match, they can confirm a product by number or name.

## Project Structure

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit UI, chat state, image upload flow, and shopping guardrail |
| `shopping_agent.py` | Groq chat/vision models, LangChain tools, and agent instructions |
| `setup_db.py` | Creates and seeds the SQLite database |
| `reviews_api.py` | Aggregates product ratings and review counts |
| `eval_agent.py` | Tool-call assertions and response-quality scoring helpers |
| `pyproject.toml` | Python version and dependency configuration |
| `uv.lock` | Locked dependencies for reproducible `uv` installs |
| `store.db` | Local catalog, reviews, preferences, and order history |

## Database Schema

| Table | Contents |
| --- | --- |
| `products` | Product ID, name, category, price, description, and organic status |
| `reviews` | Ratings and review text for products |
| `orders` | Confirmed demonstration orders |
| `user_preferences` | One local organic preference and one maximum-price preference |

Resetting or recreating the seeded catalog:

```bash
python setup_db.py
```

This refreshes product and review seed data. Existing orders and preferences are preserved.

## Evaluation Helpers

`eval_agent.py` contains:

- A small set of example test cases
- Assertions for tool names and arguments
- A response-quality prompt that asks an external judge for relevance, correctness, and format scores

It is a helper module rather than a standalone test suite. Integrate it with the agent wrapper and an LLM judge when running evaluations.

## Security and Data Notes

- Store API keys only in `.env`; never commit credentials.
- `store.db` contains local demonstration data and user preferences.
- Uploaded images are temporarily stored for vision analysis and sent to the configured Groq vision model.
- Checkout does not charge a payment method or make a real purchase.
- The assistant is limited to shopping-related chat by an input guardrail.
