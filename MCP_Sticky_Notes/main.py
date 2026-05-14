from mcp.server.fastmcp import FastMCP
import os

mcp = FastMCP("AI Sticky Notes")

NOTES_FILE =os.path.join(os.path.dirname(__file__), "notes.txt")

def ensure_file():
    if not os.path.exists(NOTES_FILE):
        with open(NOTES_FILE,"w") as f:
            f.write("")


@mcp.tool()
def add_note(message: str) -> str:
    """
    Append a new note to the sticky note file.

    Args: 
        message(str): The content to be added

    Returns: 
        str: Confirmation that the note was saved
    """
    ensure_file()
    with open(NOTES_FILE,"a") as f:
        f.write(message + "\n")
    return "Note Saved"


@mcp.tool()
def read_note() -> str:
    """
    reads note from the text file

    Returns: 
        str: Notes in the file
    """
    ensure_file()
    with open(NOTES_FILE, "r") as f:
        content = f.read().strip()
    return content or "No notes yet"


@mcp.resource("notes://latest")
def get_latest_notes() -> str:
    """
    Get the most recently added notes from the file

    Returns: 
        str: last note entry, if no notes exist, default message is returned
    """
    ensure_file()

    with open(NOTES_FILE, "r") as f:
        lines = f.readlines()
    return lines[-1].strip() if lines else "No notes yet"


@mcp.prompt()
def note_summary_prompt() -> str:
    """
    Generate a prompt asking the AI to summarize current notes

    Returns: 
        str: A prompt string that includes all notes and asks for summary.
            If no notes exist, a default message will be shown
    """
    ensure_file()
    with open(NOTES_FILE, "r") as f:
        content = f.read().strip()
    if not content:
        return "No notes Yet"
    else:
        return f"Summarize the notes: {content}"