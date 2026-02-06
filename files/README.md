# SQL Database Agent with LangChain

A natural language interface for querying SQL databases using LangChain and Groq's LLaMA model. This project demonstrates how to build an AI agent that can understand questions in plain English and translate them into SQL queries.

## Overview

This project implements a ReAct (Reasoning and Acting) agent that interacts with a SQLite database containing sales data. Users can ask questions in natural language, and the agent will automatically generate and execute the appropriate SQL queries.

## Features

- **Natural Language Queries**: Ask questions in plain English instead of writing SQL
- **ReAct Agent Architecture**: Uses reasoning and tool-calling to solve complex queries
- **SQL Toolkit Integration**: Leverages LangChain's SQL database toolkit
- **Groq LLM Integration**: Powered by LLaMA 3.1 8B model for fast inference
- **Sample Sales Database**: Includes a pre-populated sales database for testing

## Project Structure

```
.
├── reAct_DB_Agent.py      # Main agent implementation
├── init_db.py             # Database initialization script
├── sales.db               # SQLite database (generated)
├── README.md              # Project documentation
└── .env                   # Environment variables (not included)
```

## Prerequisites

- Python 3.8+
- Groq API key ([Get one here](https://console.groq.com))

## Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd <repo-name>
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install langchain langchain-community langchain-groq python-dotenv
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Usage

### 1. Initialize the Database

First, create and populate the sales database:

```bash
python init_db.py
```

This creates a `SalesDB/sales.db` file with sample sales data.

### 2. Run the Agent

Execute the main script to query the database:

```bash
python reAct_DB_Agent.py
```

The script includes an example query: "what is the total sales of laptop?"

### 3. Customize Your Queries

Edit the `question` variable in `reAct_DB_Agent.py` to ask different questions:

```python
question = "what is the total sales of laptop?"
# Try other questions like:
# question = "Who bought the most expensive item?"
# question = "What is the average price of all products?"
# question = "How many items did each customer buy?"
```

## Database Schema

The `sales` table contains the following columns:

| Column        | Type    | Description                    |
|---------------|---------|--------------------------------|
| id            | INTEGER | Primary key (auto-increment)   |
| customer_name | TEXT    | Name of the customer           |
| product_name  | TEXT    | Name of the product sold       |
| quantity      | INTEGER | Number of items purchased      |
| price         | REAL    | Price per item                 |
| sale_date     | TEXT    | Date of the sale (YYYY-MM-DD)  |

## Sample Data

The database includes 10 sample transactions:
- Alice purchased a Laptop for $999.99
- Bob purchased 2 Smartphones at $499.99 each
- Charlie purchased 3 Headphones at $199.99 each
- And more...

## How It Works

1. **Database Connection**: Connects to SQLite database using LangChain's SQLDatabase wrapper
2. **LLM Setup**: Initializes Groq's LLaMA 3.1 model for reasoning
3. **Toolkit Creation**: Sets up SQL toolkit with query execution capabilities
4. **Agent Creation**: Creates a ReAct agent that combines the LLM with SQL tools
5. **Query Processing**: Agent analyzes the question, generates SQL, executes it, and returns results

## Example Queries

```python
# Total sales for a product
"what is the total sales of laptop?"

# Customer analytics
"which customer spent the most money?"

# Product statistics
"what is the average price of all products?"

# Date-based queries
"how many sales happened in June 2024?"

# Inventory analysis
"list all products sold and their quantities"
```

## Troubleshooting

### Database Not Found Error
Make sure you run `init_db.py` first to create the database, or update the path in `reAct_DB_Agent.py` to point to the correct location.

### API Key Error
Ensure your `.env` file exists and contains a valid `GROQ_API_KEY`.

### Import Errors
Install all required packages:
```bash
pip install langchain langchain-community langchain-groq python-dotenv
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Built with [LangChain](https://github.com/langchain-ai/langchain)
- Powered by [Groq](https://groq.com/)
- Uses LLaMA 3.1 model

## Future Enhancements

- [ ] Add support for multiple databases
- [ ] Implement query caching
- [ ] Add a web interface
- [ ] Support for more complex multi-step reasoning
- [ ] Query validation and safety checks
- [ ] Export results to CSV/Excel

## Contact

For questions or feedback, please open an issue on GitHub.
