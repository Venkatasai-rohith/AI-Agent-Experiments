# AI Sticky Notes MCP Server

A basic MCP (Model Context Protocol) server built using FastMCP that provides note-taking functionality through tools, resources, and prompts.

## Features

* Add notes dynamically using MCP tools
* Read all saved notes
* Retrieve the latest note using MCP resources
* Generate AI-ready summarization prompts
* Lightweight local file-based storage

## Technologies Used

* Python
* FastMCP
* MCP (Model Context Protocol)

## Project Structure

```bash
mcp-sticky-notes/
│
├── main.py
├── notes.txt
├── requirements.txt
└── README.md
```

## MCP Components

### Tools

#### add_note(message: str)

Adds a new note to the notes file.

#### read_note()

Reads all saved notes.

---

### Resources

#### notes://latest

Returns the most recently added note.

---

### Prompts

#### note_summary_prompt()

Generates a prompt asking an AI model to summarize all stored notes.

---

## How to Run

### 1. Install Dependencies

```bash
pip install fastmcp python-dotenv
```

### 2. Run the MCP Server

```bash
python main.py
```

## Example Usage

### Add a Note

```python
add_note("Buy groceries")
```

### Read Notes

```python
read_note()
```

### Get Latest Note

```python
get_latest_notes()
```

---

## Learning Outcomes

This project helped in understanding:

* MCP server architecture
* MCP tools, resources, and prompts
* AI workflow integration
* Local state management
* File handling in Python

---

## Future Improvements

* SQLite/PostgreSQL storage
* Semantic note search
* LLM summarization
* LangGraph integration
* REST API support
* Vector database integration

---

## Author

Venkata Sai Rohith
