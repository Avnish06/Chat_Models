# LangChain Prompts

A lightweight Streamlit web app (**Research tool**) for sending prompts to OpenAI chat models via LangChain.

## Project Structure

- `prompt_ui.py` — Streamlit UI that loads environment variables, takes a user prompt, invokes `ChatOpenAI`, and displays `result.content`.
- `.env` — Local environment variables file (ignored by Git via `.gitignore`).
- `.gitignore` — Excludes `.env` from version control.
- `readme.md` — Project documentation.

## Requirements & Setup

- **Python**: `3.14.7`
- **Virtual environment**: `D:\venvs\Langchain_prompts`
- **Packages**: `langchain-openai`, `python-dotenv`, `streamlit`

To activate the existing virtual environment in PowerShell:

```powershell
D:\venvs\Langchain_prompts\Scripts\Activate.ps1
```

If setting up from scratch in a new virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install langchain-openai python-dotenv streamlit
```

## Configuration

Add your OpenAI API key to `.env`:

```env
OPENAI_API_KEY=your_api_key_here
```

## Running the App

With the virtual environment activated:

```powershell
streamlit run prompt_ui.py
```

Then open `http://localhost:8501` in your browser, enter a prompt, and click **submit**.
