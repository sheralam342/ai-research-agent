# AI Research Agent

A beginner-friendly research app built with **one CrewAI agent**, **Groq**
(`openai/gpt-oss-120b`), **DuckDuckGo search**, and **Streamlit**.

The user enters a topic. The agent searches the web and writes a structured
Markdown report with source URLs.

## Project structure

```text
ai_research_agent/
├── .streamlit/
│   └── secrets.toml.example
├── .gitignore
├── .python-version
├── app.py
├── research_crew.py
├── search_tool.py
├── requirements.txt
└── README.md
```

## 1. Get your Groq API key

1. Open https://console.groq.com/
2. Sign in and create an API key.
3. Copy the key somewhere safe.
4. Never paste the key into your Python files or commit it to GitHub.

The application uses the model ID `openai/gpt-oss-120b` through CrewAI's
Groq/LiteLLM provider string: `groq/openai/gpt-oss-120b`.

Check your Groq account for model availability, rate limits, and current
usage policies.

## 2. Upload the project to GitHub (without running it locally)

1. Download and extract this project ZIP.
2. Sign in to https://github.com/ and create a **New repository**.
3. Give it a name such as `ai-research-agent`.
4. Keep the repository **Public** if you want to use Streamlit Community
   Cloud's standard free deployment path.
5. Open the new repository and choose **Add file → Upload files**.
6. Upload the files and folders from inside `ai_research_agent` (not the
   outer ZIP file).
7. Commit the files.

Your repository's top level should contain `app.py`, `requirements.txt`,
`research_crew.py`, and `search_tool.py`.

## 3. Deploy on Streamlit Community Cloud

1. Open https://share.streamlit.io/
2. Sign in with GitHub and authorize access to your repository.
3. Choose **Create app**.
4. Select your `ai-research-agent` repository and its branch (usually `main`).
5. Set **Main file path** to `app.py`.
6. Open **Advanced settings** (or App settings) and set Python to 3.11 if
   that option is shown.
7. In the **Secrets** box, add:

   ```toml
   GROQ_API_KEY = "your-real-groq-api-key"
   ```

8. Deploy the app.

Streamlit Cloud installs the dependencies listed in `requirements.txt`.
The `.python-version` file requests Python 3.11 where supported by the
deployment environment.

## 4. How the project works

- `app.py`: displays the Streamlit page, accepts the topic, and shows the report.
- `search_tool.py`: defines a CrewAI tool that searches DuckDuckGo.
- `research_crew.py`: creates exactly one CrewAI agent, gives it a research
  task, and connects the Groq model.
- `requirements.txt`: lists Python packages needed by the cloud app.
- `.streamlit/secrets.toml.example`: shows the required secret format.

## 5. Important notes

- You do not need to run the project on your computer. GitHub stores the code;
  Streamlit Community Cloud runs the deployed application.
- The first deployment may take several minutes while packages install.
- Free hosting and API usage have limits. A large research topic may take
  longer or fail if a provider rate limit is reached.
- DuckDuckGo search results can be incomplete or temporarily unavailable.
- The agent provides source URLs based on search results, but it does not
  guarantee that every source is authoritative or that every claim is correct.
  Open and verify important references yourself.
- Do not upload `.env`, `secrets.toml`, API keys, or other credentials to GitHub.

## Troubleshooting

**`GROQ_API_KEY is missing`**
- Open your app in Streamlit Cloud.
- Go to App settings → Secrets.
- Add `GROQ_API_KEY` using the TOML example above.
- Save and reboot the app.

**Package installation fails**
- Open the Streamlit Cloud app logs and read the first package error.
- Check that the Python version is 3.11 and that `requirements.txt` is present
  in the repository root.
- Dependency APIs can change. If installation reports a version conflict,
  update the compatible package constraints and redeploy.

**Groq model error**
- Confirm that the model ID is available to your Groq account.
- Confirm the secret is correct and that your account has available usage.
