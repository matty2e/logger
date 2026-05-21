"""
valid.py — Input validation helpers.
Each function loops until the user provides acceptable input.
"""


def _get_validated(prompt: str, convert, error_msg: str):
    """
    Internal generic input loop.
    Applies 'convert' callable to raw input; retries on ValueError.
    Using ValueError specifically means KeyboardInterrupt / SystemExit
    still propagate normally so the user can always Ctrl+C to exit.
    """
    while True:
        try:
            return convert(input(prompt))
        except ValueError:
            print(error_msg)


def get_integer(prompt: str = "Please enter an integer: ") -> int:
    """Prompt until the user enters a valid whole number. Returns int."""
    return _get_validated(prompt, int, "Invalid input — please enter a whole number.")


def get_real(prompt: str = "Please enter a real number: ") -> float:
    """Prompt until the user enters a valid number. Returns float."""
    return _get_validated(prompt, float, "Invalid input — please enter a number.")


def get_string(prompt: str = "Please enter a string: ") -> str:
    """
    Prompt until the user enters a non-empty, non-whitespace string.
    Returns the original input (not stripped) so callers control formatting.
    """
    while True:
        value = input(prompt)
        if value.strip():      # Rejects empty strings AND whitespace-only input
            return value
        print("Invalid input — response cannot be blank.")


def get_y_or_n(prompt: str = "Please enter 'y' or 'n': ") -> bool:
    """
    Prompt until the user enters an affirmative or negative response.
    Accepts: y, yes, n, no  (case-insensitive).
    Returns True for yes, False for no.
    """
    yes = {"y", "yes"}
    no  = {"n", "no"}

    while True:
        answer = input(prompt).strip().lower()
        if answer in yes:
            return True
        if answer in no:
            return False
        print("Invalid input — please enter 'y' or 'n'.")