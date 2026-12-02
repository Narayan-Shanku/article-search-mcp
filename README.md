# Article Search: FastAPI + MCP mini project

One folder of `.txt` articles, exposed two ways:
1. **FastAPI** - a normal web API you call over HTTP
2. **MCP server** - a tool Claude can call from chat

Both use the same logic in `search.py`.

```
article-search/
├── articles/              <- your .txt files (5 samples included)
├── search.py              <- shared search logic
├── 01_fastapi_basics.py   <- Stage 1a: learn FastAPI
├── 02_articles_api.py     <- Stage 1b: FastAPI over the articles
├── mcp_server.py          <- Stage 2: MCP server, one tool
├── test_mcp.py            <- test the MCP server like Claude would
└── requirements.txt
```

## Setup (once)

```bash
cd ~/Desktop/article-search
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Stage 1a - FastAPI basics

```bash
uvicorn 01_fastapi_basics:app --reload
```
Open http://127.0.0.1:8000/docs. Try each endpoint with "Try it out".
Learn: path params, query params, request body (Pydantic), 404 errors.
`--reload` restarts the server whenever you save the file. Ctrl+C to stop.

## Stage 1b - Articles API

```bash
uvicorn 02_articles_api:app --reload
```
- http://127.0.0.1:8000/articles
- http://127.0.0.1:8000/articles/search?q=sla
- http://127.0.0.1:8000/articles/aws-outage-claims
- http://127.0.0.1:8000/docs

---

## Stage 2 - MCP server

### Test it first
```bash
python test_mcp.py
```
You should see `Tools: ['search_articles']` and two results for "SLA".

Optional visual tester (needs Node.js installed):
```bash
mcp dev mcp_server.py
```

### Connect it to the Claude desktop app

1. Get your two absolute paths:
   ```bash
   which python          # with venv active -> .../article-search/venv/bin/python
   pwd                   # -> .../article-search
   ```
2. Open the config file (creates it if missing):
   ```bash
   open -e ~/Library/Application\ Support/Claude/claude_desktop_config.json
   ```
   Or in the Claude app: Settings -> Developer -> Edit Config.
3. Add this (use YOUR paths; keep any servers already in the file):
   ```json
   {
     "mcpServers": {
       "article-search": {
         "command": "/Users/achyuthnarayan/Desktop/article-search/venv/bin/python",
         "args": ["/Users/achyuthnarayan/Desktop/article-search/mcp_server.py"]
       }
     }
   }
   ```
4. Fully quit Claude (Cmd+Q, not just close the window) and reopen it.
5. In a new chat, ask: **"Search my articles for SLA and summarize what you find."**
   Claude will ask permission to use `search_articles` the first time.

### If it doesn't show up
- Logs: `~/Library/Logs/Claude/mcp-server-article-search.log`
- Use absolute paths everywhere. Claude doesn't start in your folder or venv.
- Never `print()` in `mcp_server.py`. stdout is the protocol channel.
- JSON must be valid: no trailing commas.

---

## Next steps
- Add a second tool: `read_article(article_id)` using `search.get_article`.
- Drop your own Medium drafts or notes into `articles/`.
- Point it at another folder: add `"env": {"ARTICLES_DIR": "/path/to/folder"}` to the config.
