# AI SQL Data Analyst Agent

A Streamlit application and notebook prototype that let a user ask natural-language questions about tabular data. The project uses a language model to draft SQL, runs queries against a SQLite database, and displays query results with a simple chart when possible.

## Project Components

- `app.py` — Streamlit interface for uploading a CSV, previewing it, asking questions, viewing the response, and plotting tabular query results.
- `agent.py` — builds a LangChain SQL agent backed by Groq.
- `database.py` — loads an uploaded CSV into a local SQLite database table.
- `requirements.txt` — Python packages used by the Streamlit app.
- `sql_database_on_questions/AI_SQL_Data_Analyst_Agent.ipynb` — notebook prototype that creates a small customer dataset, stores it in SQLite, generates SQL from a question, runs the query, and plots two-column results.

## How It Works

1. Upload a CSV through the Streamlit app.
2. The app reads the CSV with pandas and writes it to a SQLite table named `data`.
3. A user submits a natural-language question.
4. The SQL agent generates and runs a database query, then returns a response.
5. If the returned text can be read as a SQL query and produces at least two columns, the app attempts a bar chart.

The notebook follows a separate demonstration flow using a sample `customers` table and a prompt such as “Average Annual_Income by Gender.”

## Requirements

- Python 3.9 or later
- A Groq API key for language-model requests
- Packages listed in `requirements.txt`
- Additional LangChain provider packages for the current code paths:
  - `langchain-groq` for `agent.py`
  - `langchain-openai` for the notebook's Groq-compatible OpenAI client

Install the packages with:

```bash
pip install -r requirements.txt
pip install langchain-groq langchain-openai
```

## Run the Streamlit App

1. Clone the repository and change into its folder:

   ```bash
   git clone [repository URL]
   cd [repository folder]
   ```

2. Install the dependencies using the commands above.
3. Configure your Groq API key as an environment variable named `GROQ_API_KEY`.
4. Update `agent.py` to read `GROQ_API_KEY` from the environment; the current code uses a placeholder string instead.
5. Start the app:

   ```bash
   streamlit run app.py
   ```

6. Upload a CSV and ask a question about its columns.

## Run the Notebook

Open `sql_database_on_questions/AI_SQL_Data_Analyst_Agent.ipynb` in Jupyter or Google Colab and run the cells in order. The notebook builds a sample dataset and SQLite database. Before running it, replace the embedded credential with a securely supplied environment variable as described in the Security section.

## Security and Data Handling

- **Credential found in notebook:** `AI_SQL_Data_Analyst_Agent.ipynb` contains a hard-coded Groq API credential. Revoke or rotate that key before uploading the notebook, remove the credential from the notebook and any repository history, and load the replacement from an environment variable. Do not paste secrets into source code or commit `.env` files.
- The `.env` file supplied with the project has no variable assignments. Keep local secrets in an ignored `.env` file and commit a `.env.example` containing variable names only if needed.
- Uploaded CSV contents are written to a local SQLite database file (`data.db` by default). Avoid uploading sensitive data unless you have permission and have assessed where prompts and query context are sent.
- Generated SQL and model responses should be reviewed before use. Restrict database permissions and query behavior before using the app with important or sensitive data.

## Current Limitations

- The current `agent.py` does not load `GROQ_API_KEY`; it passes a placeholder value to the Groq client.
- `requirements.txt` does not list `langchain-groq` or `langchain-openai`, which are imported by the app and notebook respectively.
- The app infers that the model response is directly executable SQL and tries to pass the full response to pandas. Natural-language text around SQL can cause query execution to fail.
- The app's charting is a basic bar chart using the first two result columns.
- The notebook is a small five-row demonstration; the Streamlit app is the CSV upload workflow.

## Repository Structure

```text
.
├── app.py
├── agent.py
├── database.py
├── requirements.txt
└── sql_database_on_questions/
    └── AI_SQL_Data_Analyst_Agent.ipynb
```



