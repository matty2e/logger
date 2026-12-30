"""
logger.py — Main application module for the Logger journaling app.
An EmptyDarkMode Program
"""

import valid as v  # valid.py: get_string, get_integer, get_y_or_n
import datetime
import os
import textwrap
import re
import json

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

MAX_SUBJECT_LENGTH    = 25
TEXT_WRAP_WIDTH       = 80
LOG_FILE_EXTENSION    = ".txt"

MASTER_FOLDER_NAME    = "logger_directories"    # Lives in ~/Documents
LOGS_FOLDER_NAME      = "_logs"                 # Lives inside MASTER_FOLDER
ARCHIVE_FOLDER_NAME   = "_activity_archive"     # Lives inside _logs/
EXPORTS_FOLDER_NAME   = "_exports"              # Lives inside MASTER_FOLDER
ACTIVITY_LOG_FILENAME = "_activity_log.txt"     # Lives inside _logs/
TAG_LOG_FILENAME      = "_tag_log.txt"          # Lives inside _logs/
TAG_CONFIG_FILENAME   = "_tags_config.json"     # Lives inside MASTER_FOLDER

LOGO_ART = r"""
        __
       / /   ____  ____ _____ ____  _____
      / /   / __ \/ __ `/ __ `/ _ \/ ___/
     / /___/ /_/ / /_/ / /_/ /  __/ /
    /_____/\____/\__, /\__, /\___/_/
                /____//____/
"""


# ---------------------------------------------------------------------------
# Header / Display
# ---------------------------------------------------------------------------

def print_full_header(journal_name=None):
    """
    Prints the full ASCII art logo followed by an info bar.
    Used on the welcome screen and main menu only.
    """
    date_str = datetime.datetime.now().strftime("%a, %b %d %Y")
    if journal_name:
        info = f"  [ {journal_name} ]  |  {date_str}"
    else:
        info = f"  An EmptyDarkMode Program  |  {date_str}"

    rule = "  " + "=" * (len(info) - 2)

    print(LOGO_ART)
    print(info)
    print(rule)
    print()


def clear_and_full_header(journal_name=None):
    """Clears the screen then prints the full logo header. For welcome + main menu."""
    clear_screen()
    print_full_header(journal_name)


def print_header(journal_name=None):
    """
    Prints a compact 2-line app header at the top of sub-screens
    (entry writing, search, view, tag management, export).
    Line 1: App name // active journal + today's date
    Line 2: Underline rule (ASCII only, universally compatible)
    """
    date_str = datetime.datetime.now().strftime("%a, %b %d %Y")
    if journal_name:
        info = f"[ {journal_name} ]  |  {date_str}"
    else:
        info = f"An EmptyDarkMode Program  |  {date_str}"

    line1 = f"  L O G G E R  //  {info}"
    line2 = "  " + "=" * (len(line1) - 2)

    print(line1)
    print(line2)
    print()


def clear_and_header(journal_name=None):
    """Clears the screen then prints the compact sub-screen header."""
    clear_screen()
    print_header(journal_name)


# ---------------------------------------------------------------------------
# Welcome / Utility
# ---------------------------------------------------------------------------

def welcome_message():
    """Displays a brief welcome message below the header on first launch."""
    print("  Welcome — your journal is ready.\n")


def clear_screen():
    """
    Clears the terminal screen.
    Uses ANSI escape codes directly to avoid subprocess / TTY issues.
    Falls back to 'cls' on Windows.
    """
    if os.name == 'nt':
        os.system('cls')
    else:
        print('\033[2J\033[H', end='', flush=True)


def end_journal():
    """Displays an exit message."""
    print("Understood. Have a great day!")


def pause(prompt="Press Enter to return to the main menu..."):
    """
    Waits for the user to press Enter.
    Prompt and input are handled in a single input() call to avoid the
    stdout/stdin ordering issue that can require a double-Enter in some
    terminal environments (PyCharm, VS Code console, remote sessions).
    """
    input(f"\n{prompt}")


# ---------------------------------------------------------------------------
# Folder / Path Helpers
# ---------------------------------------------------------------------------

def get_master_folder():
    """
    Returns the path to the master 'logger_directories' folder inside ~/Documents.
    Creates master/, _logs/, _logs/_activity_archive/, and _exports/ if absent.
    Returns the master folder path, or None on error.
    """
    documents = os.path.expanduser("~/Documents")
    master    = os.path.join(documents, MASTER_FOLDER_NAME)
    logs_dir  = os.path.join(master, LOGS_FOLDER_NAME)
    archive   = os.path.join(logs_dir, ARCHIVE_FOLDER_NAME)
    exports   = os.path.join(master, EXPORTS_FOLDER_NAME)

    for path in (master, logs_dir, archive, exports):
        if not os.path.exists(path):
            try:
                os.makedirs(path)
            except OSError as e:
                print(f"Error creating folder '{path}': {e}")
                return None
    return master


def get_logs_folder(master_folder):
    """Returns the path to the _logs/ subfolder."""
    return os.path.join(master_folder, LOGS_FOLDER_NAME)


def get_archive_folder(master_folder):
    """Returns the path to _logs/_activity_archive/."""
    return os.path.join(master_folder, LOGS_FOLDER_NAME, ARCHIVE_FOLDER_NAME)


def get_exports_folder(master_folder):
    """Returns the path to the _exports/ subfolder."""
    return os.path.join(master_folder, EXPORTS_FOLDER_NAME)


def get_activity_log_path(master_folder):
    """Returns the full path to the current activity log file."""
    return os.path.join(master_folder, LOGS_FOLDER_NAME, ACTIVITY_LOG_FILENAME)


def get_tag_log_path(master_folder):
    """Returns the full path to the tag change log file."""
    return os.path.join(master_folder, LOGS_FOLDER_NAME, TAG_LOG_FILENAME)


def get_tag_config_path(master_folder):
    """Returns the full path to the tag configuration JSON file."""
    return os.path.join(master_folder, TAG_CONFIG_FILENAME)


def get_month_subfolder(journal_dir):
    """
    Returns the path to the current month's subfolder inside a journal directory.
    Format: YYYY-MM  (e.g. '2026-05')
    Creates the subfolder if it doesn't already exist.
    Returns the path, or None on error.
    """
    month_name = datetime.datetime.now().strftime("%Y-%m")
    month_path = os.path.join(journal_dir, month_name)

    if not os.path.exists(month_path):
        try:
            os.makedirs(month_path)
        except OSError as e:
            print(f"Error creating month folder '{month_path}': {e}")
            return None
    return month_path


def create_directory_if_not_exists(full_path_to_folder):
    """
    Creates a directory if it does not already exist.
    Returns True if directory exists or was created successfully, False on error.
    """
    if not os.path.exists(full_path_to_folder):
        try:
            os.makedirs(full_path_to_folder)
            print(f"Directory '{os.path.basename(full_path_to_folder)}' created.")
            return True
        except OSError as e:
            print(f"Error creating directory '{full_path_to_folder}': {e}")
            return False
    return True


def collect_log_files(journal_dir):
    """
    Walks all month subfolders inside a journal directory and returns a sorted
    list of full paths to every .txt log file found, oldest month first.
    """
    all_files = []
    for root, dirs, files in os.walk(journal_dir):
        dirs.sort()  # Walk month folders in chronological order
        for filename in sorted(files):
            if filename.endswith(LOG_FILE_EXTENSION):
                all_files.append(os.path.join(root, filename))
    return all_files


# ---------------------------------------------------------------------------
# Migration — Structural Updates
# ---------------------------------------------------------------------------

def migrate_to_new_structure(master_folder):
    """
    One-time migration from the old flat structure to the current organized
    layout.
    Moves:
      - _activity_log.txt  :  master root  →  _logs/
      - _archive/          :  master root  →  _logs/_activity_archive/  (rename included)
    Safe to call on every launch — silent no-op if already up to date.
    """
    logs_dir    = get_logs_folder(master_folder)
    new_archive = get_archive_folder(master_folder)

    old_log_path  = os.path.join(master_folder, ACTIVITY_LOG_FILENAME)
    new_log_path  = get_activity_log_path(master_folder)
    old_archive   = os.path.join(master_folder, "_archive")  # Original folder name

    migrated = []

    # Move _activity_log.txt from master root → _logs/ (if not already there)
    if os.path.exists(old_log_path) and not os.path.exists(new_log_path):
        try:
            os.rename(old_log_path, new_log_path)
            migrated.append(f"  {ACTIVITY_LOG_FILENAME}  ->  {LOGS_FOLDER_NAME}/")
        except OSError as e:
            print(f"Warning: Could not migrate activity log: {e}")

    # Move _archive/ contents → _logs/_activity_archive/ (rename + relocate)
    if os.path.exists(old_archive) and os.path.isdir(old_archive):
        try:
            for filename in os.listdir(old_archive):
                src = os.path.join(old_archive, filename)
                dst = os.path.join(new_archive, filename)
                if not os.path.exists(dst):
                    os.rename(src, dst)
            # Remove the now-empty old archive folder
            if not os.listdir(old_archive):
                os.rmdir(old_archive)
            migrated.append(
                f"  _archive/  ->  {LOGS_FOLDER_NAME}/{ARCHIVE_FOLDER_NAME}/"
            )
        except OSError as e:
            print(f"Warning: Could not migrate archive folder: {e}")

    if migrated:
        print("\n--- Structure Update ---")
        for item in migrated:
            print(item)
        print("  Your files are now in the updated folder layout.")
        pause("Press Enter to continue...")


def migrate_existing_logs(journal_dir):
    """
    One-time migration for legacy flat-structure journals.
    Finds any .txt log files sitting loose in the root of journal_dir and
    moves them into the correct YYYY-MM/ month subfolder based on the date
    parsed from their filename (expected format: MM-DD-YYYY.txt).

    Safe to call on every launch — silently returns if there is nothing to do.
    Will never overwrite a file that already exists at the destination.
    """
    date_pattern = re.compile(r'^(\d{2})-(\d{2})-(\d{4})\.txt$')

    try:
        loose_files = sorted([
            f for f in os.listdir(journal_dir)
            if os.path.isfile(os.path.join(journal_dir, f))
            and f.endswith(LOG_FILE_EXTENSION)
            and f != ACTIVITY_LOG_FILENAME
        ])
    except OSError as e:
        print(f"Error scanning '{journal_dir}': {e}")
        return

    if not loose_files:
        return  # Nothing to migrate

    moved   = 0
    skipped = 0
    print(f"\n--- Organising {len(loose_files)} existing log file(s) ---")

    for filename in loose_files:
        match = date_pattern.match(filename)
        if not match:
            print(f"  Skipped (unrecognised filename): {filename}")
            skipped += 1
            continue

        month_str, _, year_str = match.groups()  # MM, DD, YYYY
        month_folder_name = f"{year_str}-{month_str}"
        month_folder_path = os.path.join(journal_dir, month_folder_name)

        if not os.path.exists(month_folder_path):
            try:
                os.makedirs(month_folder_path)
            except OSError as e:
                print(f"  Error creating '{month_folder_name}/': {e}")
                skipped += 1
                continue

        src = os.path.join(journal_dir, filename)
        dst = os.path.join(month_folder_path, filename)

        if os.path.exists(dst):
            print(f"  Skipped (already exists): {month_folder_name}/{filename}")
            skipped += 1
            continue

        try:
            os.rename(src, dst)
            print(f"  {filename}  ->  {month_folder_name}/")
            moved += 1
        except OSError as e:
            print(f"  Error moving '{filename}': {e}")
            skipped += 1

    print(f"\n  Done — {moved} file(s) moved, {skipped} skipped.")
    pause("Press Enter to continue...")


# ---------------------------------------------------------------------------
# Activity Log
# ---------------------------------------------------------------------------

def check_and_archive_activity_log(master_folder):
    """
    Called once on startup. Checks whether the current activity log belongs to
    a previous month. If so, moves it into _logs/_activity_archive/ with a
    dated filename (e.g. _activity_log_2026-04.txt).
    """
    activity_log_path = get_activity_log_path(master_folder)

    if not os.path.exists(activity_log_path):
        return

    try:
        with open(activity_log_path, "r") as f:
            first_line = f.readline().strip()
    except IOError:
        return

    if not first_line:
        return

    try:
        log_date_str = first_line.split("|")[0].strip()
        log_date     = datetime.datetime.strptime(log_date_str, "%Y-%m-%d")
    except (ValueError, IndexError):
        return

    current_month = datetime.datetime.now().strftime("%Y-%m")
    log_month     = log_date.strftime("%Y-%m")

    if log_month != current_month:
        archive_path = os.path.join(
            get_archive_folder(master_folder),
            f"_activity_log_{log_month}.txt"
        )
        try:
            os.rename(activity_log_path, archive_path)
            print(f"Activity log for {log_month} has been archived.")
        except OSError as e:
            print(f"Warning: Could not archive activity log: {e}")


def log_activity(master_folder, entry_subject):
    """
    Appends a single-line record to the activity log each time an entry is written.
    Format: YYYY-MM-DD | HH:MM:SS | Subject
    """
    activity_log_path = get_activity_log_path(master_folder)
    now = datetime.datetime.now()

    try:
        with open(activity_log_path, "a") as log:
            log.write(
                f"{now.strftime('%Y-%m-%d')} | "
                f"{now.strftime('%H:%M:%S')} | "
                f"{entry_subject}\n"
            )
    except IOError as e:
        print(f"Warning: Could not update activity log: {e}")


# ---------------------------------------------------------------------------
# Tag System
# ---------------------------------------------------------------------------

def load_tags(master_folder):
    """
    Loads the tag list from _tags_config.json.
    Returns a list of dicts: [{"name": "work", "short": "wrk"}, ...]
    Returns an empty list if the file doesn't exist or can't be parsed.
    """
    path = get_tag_config_path(master_folder)
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r") as f:
            return json.load(f)
    except (IOError, json.JSONDecodeError):
        return []


def save_tags(master_folder, tags):
    """Saves the tag list to _tags_config.json."""
    path = get_tag_config_path(master_folder)
    try:
        with open(path, "w") as f:
            json.dump(tags, f, indent=2)
    except IOError as e:
        print(f"Warning: Could not save tags: {e}")


def log_tag_change(master_folder, action, tag_name, tag_short):
    """
    Appends a record to the tag change log.
    Format: YYYY-MM-DD | HH:MM:SS | ACTION   | name (short)
    """
    tag_log_path = get_tag_log_path(master_folder)
    now = datetime.datetime.now()
    try:
        with open(tag_log_path, "a") as f:
            f.write(
                f"{now.strftime('%Y-%m-%d')} | "
                f"{now.strftime('%H:%M:%S')} | "
                f"{action:<8} | "
                f"{tag_name} ({tag_short})\n"
            )
    except IOError as e:
        print(f"Warning: Could not update tag log: {e}")


def select_tags_for_entry(master_folder):
    """
    Presents the tag list and lets the user pick up to 3 tags for a log entry.
    Validates all numeric input — rejects letters and out-of-range numbers.
    Returns a tuple: (shorthand_string, full_names_list)
      e.g. ("[wrk, dea]", ["work", "idea"])
    Returns ("", []) if no tags are selected or none are configured.
    """
    tags = load_tags(master_folder)
    if not tags:
        print("  (No tags configured — add them via option 4: Manage Tags)")
        return "", []

    print("\n  --- Tag Selection (up to 3) ---")
    for i, tag in enumerate(tags, start=1):
        print(f"    {i}. {tag['name']}  [{tag['short']}]")
    print("    0. No tags / done")

    selected = []
    for slot in range(1, 4):
        if len(selected) >= 3:
            break
        done = False
        while True:
            raw = input(f"  Tag {slot} (# or Enter to finish): ").strip()
            if not raw or raw == "0":
                done = True
                break
            if not raw.isdigit() or len(raw) > 2:
                print(f"  Please enter a number between 1 and {len(tags)}, or press Enter to finish.")
                continue
            idx = int(raw)
            if not (1 <= idx <= len(tags)):
                print(f"  No tag #{raw} — choose a number between 1 and {len(tags)}.")
                continue
            tag = tags[idx - 1]
            if tag in selected:
                print("  Already selected — choose a different tag.")
                continue
            selected.append(tag)
            break
        if done:
            break

    if not selected:
        return "", []

    short_str  = "[" + ", ".join(t["short"] for t in selected) + "]"
    full_names = [t["name"] for t in selected]
    return short_str, full_names


def manage_tags_menu(master_folder, journal_name=None):
    """
    Menu for viewing, adding, and removing tags from the personal tag library.
    All inputs are validated with error-and-retry loops.
    Tag changes are recorded in _logs/_tag_log.txt.
    """
    while True:
        clear_and_header(journal_name)
        tags = load_tags(master_folder)

        print("--- Manage Tags ---\n")
        if tags:
            print("  Your tags:")
            for i, tag in enumerate(tags, start=1):
                print(f"    {i}. {tag['name']}  [{tag['short']}]")
        else:
            print("  No tags defined yet.")

        print("\n  a. Add a tag")
        if tags:
            print("  r. Remove a tag")
        print("  0. Back to main menu")

        # --- Validated menu choice ---
        valid_choices = {"0", "a"} | ({"r"} if tags else set())
        while True:
            choice = input("\nChoice: ").strip().lower()
            if choice in valid_choices:
                break
            options = ", ".join(sorted(valid_choices))
            print(f"  Invalid — please enter one of: {options}")

        if choice == "0":
            break

        elif choice == "a":
            name = v.get_string("  Tag name (e.g. 'work'): ").strip().lower()

            # --- Validated shorthand: 2-4 letters only ---
            while True:
                short = input("  Shorthand, 2-4 letters (e.g. 'wrk'): ").strip().lower()
                if 2 <= len(short) <= 4 and short.isalpha():
                    break
                print("  Shorthand must be 2-4 letters (a-z only) — please try again.")

            if any(t["name"] == name or t["short"] == short for t in tags):
                print("  A tag with that name or shorthand already exists.")
                pause("Press Enter to continue...")
                continue

            new_tag = {"name": name, "short": short}
            tags.append(new_tag)
            save_tags(master_folder, tags)
            log_tag_change(master_folder, "ADDED", name, short)
            print(f"\n  Tag '{name} [{short}]' added.")
            pause("Press Enter to continue...")

        elif choice == "r" and tags:
            # --- Validated remove number: digits only, must be in range ---
            while True:
                raw = input(f"  Enter tag number to remove (1-{len(tags)}): ").strip()
                if not raw.isdigit() or len(raw) > 2:
                    print(f"  Please enter a number between 1 and {len(tags)}.")
                    continue
                idx = int(raw) - 1
                if 0 <= idx < len(tags):
                    break
                print(f"  No tag #{raw} — choose a number between 1 and {len(tags)}.")

            tag = tags[idx]
            confirm = v.get_y_or_n(
                f"  Remove '{tag['name']} [{tag['short']}]'? "
                f"Note: existing entries using this tag are not affected. (y/n): "
            )
            if confirm:
                tags.pop(idx)
                save_tags(master_folder, tags)
                log_tag_change(master_folder, "REMOVED", tag["name"], tag["short"])
                print(f"  Tag '{tag['name']}' removed.")
            pause("Press Enter to continue...")


# ---------------------------------------------------------------------------
# Directory Selection Menu
# ---------------------------------------------------------------------------

def select_or_create_directory(master_folder):
    """
    Scans logger_directories for existing journal folders and presents a numbered
    menu. The user can pick an existing directory or create a new one.
    System folders (_logs, _exports) are hidden from the list.
    Returns the full path to the chosen directory, or None to exit.
    """
    hidden = {LOGS_FOLDER_NAME, EXPORTS_FOLDER_NAME}

    try:
        existing_dirs = sorted([
            d for d in os.listdir(master_folder)
            if os.path.isdir(os.path.join(master_folder, d))
            and d not in hidden
        ])
    except OSError as e:
        print(f"Error reading master folder: {e}")
        return None

    clear_and_full_header()
    print("--- Select a Log Directory ---\n")

    if existing_dirs:
        for i, name in enumerate(existing_dirs, start=1):
            dir_path    = os.path.join(master_folder, name)
            entry_count = len(collect_log_files(dir_path))
            label       = f"log{'s' if entry_count != 1 else ''}"
            print(f"  {i}. {name}  ({entry_count} {label})")

        create_option = len(existing_dirs) + 1
        exit_option   = len(existing_dirs) + 2
        print(f"  {create_option}. Create a new directory")
        print(f"  {exit_option}. Exit")
    else:
        print("  No existing log directories found.")
        print("  1. Create a new directory")
        print("  2. Exit")
        create_option = 1
        exit_option   = 2

    while True:
        choice = v.get_integer("\nEnter your choice: ")

        if choice == exit_option:
            return None

        elif choice == create_option:
            new_name = v.get_string("Enter a name for the new log directory: ")
            new_path = os.path.join(master_folder, new_name)
            if create_directory_if_not_exists(new_path):
                return new_path
            else:
                print("Could not create directory. Please try again.")

        elif 1 <= choice <= len(existing_dirs):
            chosen = os.path.join(master_folder, existing_dirs[choice - 1])
            print(f"  Using: {existing_dirs[choice - 1]}")
            return chosen

        else:
            print("  Invalid choice. Please try again.")


# ---------------------------------------------------------------------------
# Entry Helpers
# ---------------------------------------------------------------------------

def get_entry_subject():
    """
    Prompts the user for a log subject and enforces the character limit.
    The max length is shown in the prompt itself — no counter displayed.
    Returns the validated subject string.
    """
    while True:
        subject = v.get_string(f"\nLog subject (max {MAX_SUBJECT_LENGTH} chars): ")
        if len(subject) <= MAX_SUBJECT_LENGTH:
            return subject
        print(f"  Too long ({len(subject)} chars) — please limit to {MAX_SUBJECT_LENGTH}.")


def display_file_contents(file_path):
    """Reads and prints the entire content of a specified file."""
    try:
        with open(file_path, "r") as file:
            print(file.read())
    except FileNotFoundError:
        print(f"Error: File not found at '{file_path}'")
    except IOError as e:
        print(f"Error reading file '{file_path}': {e}")


# ---------------------------------------------------------------------------
# File Write Helpers
# ---------------------------------------------------------------------------

def create_log_file(file_path, dt, subject_title, tag_short, tag_full_list, entry_text):
    """
    Creates a new log file with an initial entry.
    :param file_path:      Full path where the log file should be created.
    :param dt:             datetime object for this entry.
    :param subject_title:  Subject of the entry.
    :param tag_short:      Shorthand tag string, e.g. "[wrk, dea]" (or "").
    :param tag_full_list:  List of full tag names, e.g. ["work", "idea"] (or []).
    :param entry_text:     Main body text of the entry.
    """
    formatted_entry = textwrap.fill(entry_text, width=TEXT_WRAP_WIDTH)
    date_str        = dt.strftime("%A, %B %d, %Y")
    time_str        = dt.strftime("%H:%M")
    subject_line    = f"{subject_title}  {tag_short}".rstrip() if tag_short else subject_title

    try:
        with open(file_path, "w") as file:
            file.write(f"--- Log for {date_str} ---\n")
            file.write(f"--- Initial Entry at {time_str} ---\n")
            file.write(f"{subject_line}\n")
            if tag_full_list:
                file.write(f"Tags: {', '.join(tag_full_list)}\n")
            file.write(f"{formatted_entry}\n")
        print("New log file created successfully.")
    except IOError as e:
        print(f"Error creating file '{file_path}': {e}")


def append_entry_to_file(file_path, timestamp, subject_title, tag_short, tag_full_list, entry_text):
    """
    Appends a new entry to an existing log file.
    :param file_path:      Full path to the log file.
    :param timestamp:      Timestamp string for the entry (HH:MM:SS).
    :param subject_title:  Subject of the entry.
    :param tag_short:      Shorthand tag string, e.g. "[wrk, dea]" (or "").
    :param tag_full_list:  List of full tag names (or []).
    :param entry_text:     Main body text of the entry.
    """
    formatted_entry = textwrap.fill(entry_text, width=TEXT_WRAP_WIDTH)
    subject_line    = f"{subject_title}  {tag_short}".rstrip() if tag_short else subject_title

    try:
        with open(file_path, "a") as file:
            file.write(f"\n--- Entry at {timestamp} ---\n")
            file.write(f"{subject_line}\n")
            if tag_full_list:
                file.write(f"Tags: {', '.join(tag_full_list)}\n")
            file.write(f"{formatted_entry}\n")
        print("Log entry appended successfully.")
    except IOError as e:
        print(f"Error writing to file '{file_path}': {e}")


# ---------------------------------------------------------------------------
# Core Application Logic
# ---------------------------------------------------------------------------

def handle_log_entry(journal_dir, master_folder):
    """
    Handles creating a new log file for the day or appending to an existing one.
    Prompts for subject (with character counter), tags, and entry text.
    Stores logs inside a YYYY-MM/ month subfolder and records to the activity log.
    """
    journal_name     = os.path.basename(journal_dir)
    current_datetime = datetime.datetime.now()

    month_folder = get_month_subfolder(journal_dir)
    if month_folder is None:
        print("Error: Could not access the month folder.")
        pause()
        return

    file_name = current_datetime.strftime("%m-%d-%Y") + LOG_FILE_EXTENSION
    file_path = os.path.join(month_folder, file_name)
    timestamp = current_datetime.strftime("%H:%M:%S")

    clear_and_header(journal_name)
    print("--- New Log Entry ---\n")

    entry_subject        = get_entry_subject()
    tag_short, tag_full  = select_tags_for_entry(master_folder)
    entry_text           = v.get_string("\nEntry: ")

    if os.path.exists(file_path):
        print(f"\n--- Today's Log ({current_datetime.strftime('%m-%d-%Y')}) ---")
        display_file_contents(file_path)
        print("------------------------------------------")
        print("Adding a new entry to today's log.\n")
        append_entry_to_file(file_path, timestamp, entry_subject, tag_short, tag_full, entry_text)
    else:
        print(f"\n--- Creating New Log for Today ({current_datetime.strftime('%m-%d-%Y')}) ---")
        create_log_file(file_path, current_datetime, entry_subject, tag_short, tag_full, entry_text)

    log_activity(master_folder, entry_subject)
    pause()


def search_logs(journal_dir, master_folder):
    """
    Search all log files in the active journal directory.
    Offers two modes:
      1. Keyword — case-insensitive text search across all entries.
      2. Tag     — filters entries by a tag from the managed tag library.
    """
    journal_name = os.path.basename(journal_dir)
    clear_and_header(journal_name)
    print("--- Search Logs ---\n")
    print("  1. Search by keyword")
    print("  2. Search by tag")
    print("  0. Cancel")

    mode = v.get_integer("\nSearch type: ")

    if mode == 0:
        return

    # --- Keyword search ---
    elif mode == 1:
        search_term   = v.get_string("\nSearch term: ")
        all_log_files = collect_log_files(journal_dir)
        found_results = False

        clear_and_header(journal_name)
        print(f"--- Keyword: '{search_term}' in '{journal_name}' ---\n")

        if not all_log_files:
            print("No log files found.")
            pause()
            return

        for file_path in all_log_files:
            rel_path = os.path.relpath(file_path, journal_dir)
            try:
                with open(file_path, "r") as file:
                    lines          = file.readlines()
                    file_has_match = False

                    for i, line in enumerate(lines):
                        if re.search(re.escape(search_term), line, re.IGNORECASE):
                            if not file_has_match:
                                print(f"\n=== Found in: {rel_path} ===")
                                file_has_match = True
                                found_results  = True
                            print(f"  Line {i + 1}: {line.strip()}")

                    if file_has_match:
                        print("  " + "-" * 40)

            except Exception as e:
                print(f"Error reading '{rel_path}': {e}")

        if not found_results:
            print("No entries found matching your search term.")

    # --- Tag search ---
    elif mode == 2:
        tags = load_tags(master_folder)
        if not tags:
            print("\n  No tags configured. Add tags via option 4: Manage Tags.")
            pause()
            return

        clear_and_header(journal_name)
        print("--- Search by Tag ---\n")
        for i, tag in enumerate(tags, start=1):
            print(f"  {i}. {tag['name']}  [{tag['short']}]")

        tag_choice = v.get_integer("\nSelect tag number: ")
        if not (1 <= tag_choice <= len(tags)):
            print("Invalid selection.")
            pause()
            return

        selected_tag  = tags[tag_choice - 1]
        all_log_files = collect_log_files(journal_dir)
        found_results = False

        clear_and_header(journal_name)
        print(f"--- Tag: '{selected_tag['name']}' in '{journal_name}' ---\n")

        for file_path in all_log_files:
            rel_path = os.path.relpath(file_path, journal_dir)
            try:
                with open(file_path, "r") as file:
                    lines          = file.readlines()
                    file_has_match = False

                    for i, line in enumerate(lines):
                        # Match the Tags: line for this specific tag name
                        if re.search(
                            rf'^Tags:.*\b{re.escape(selected_tag["name"])}\b',
                            line, re.IGNORECASE
                        ):
                            if not file_has_match:
                                print(f"\n=== Found in: {rel_path} ===")
                                file_has_match = True
                                found_results  = True
                            # Show surrounding context lines (entry header + body)
                            start = max(0, i - 2)
                            end   = min(len(lines), i + 4)
                            for j in range(start, end):
                                print(f"  {lines[j].rstrip()}")
                            print()

            except Exception as e:
                print(f"Error reading '{rel_path}': {e}")

        if not found_results:
            print(f"  No entries found tagged '{selected_tag['name']}'.")

    else:
        print("Invalid search type.")

    print("\n--- Search complete ---")
    pause()


def view_past_logs(journal_dir):
    """
    Lists all available log files grouped by month subfolder.
    Allows the user to select any entry to read its full contents.
    """
    journal_name  = os.path.basename(journal_dir)
    all_log_files = collect_log_files(journal_dir)

    if not all_log_files:
        clear_and_header(journal_name)
        print("\nNo past log entries found.")
        pause()
        return

    clear_and_header(journal_name)
    print("--- Available Log Entries ---")

    current_month_folder = None
    for i, file_path in enumerate(all_log_files, start=1):
        month_folder = os.path.basename(os.path.dirname(file_path))
        filename     = os.path.basename(file_path)

        if month_folder != current_month_folder:
            try:
                month_label = datetime.datetime.strptime(month_folder, "%Y-%m").strftime("%B %Y")
            except ValueError:
                month_label = month_folder
            print(f"\n  {month_label}")
            print(f"  {'=' * len(month_label)}")
            current_month_folder = month_folder

        date_display = filename.replace(LOG_FILE_EXTENSION, "")
        print(f"    {i}. {date_display}")

    while True:
        try:
            choice = v.get_integer("\nEnter the number to view (or 0 to cancel): ")
            if choice == 0:
                print("Cancelled.")
                break
            elif 1 <= choice <= len(all_log_files):
                selected_path = all_log_files[choice - 1]
                rel_path      = os.path.relpath(selected_path, journal_dir)
                clear_and_header(journal_name)
                print(f"\n--- {rel_path} ---\n")
                display_file_contents(selected_path)
                print("\n" + "=" * 40)
                break
            else:
                print(f"  Invalid choice. Enter 1–{len(all_log_files)} or 0 to cancel.")
        except ValueError:
            print("  Invalid input. Please enter a number.")

    pause()


# ---------------------------------------------------------------------------
# Export System
# ---------------------------------------------------------------------------

def parse_log_file(file_path):
    """
    Parses a single log file into a list of structured entry dicts.
    Each dict: { 'date': str, 'time': str, 'subject': str, 'tags': [str], 'body': str }
    Date is derived from the filename (MM-DD-YYYY.txt).
    """
    entries  = []
    filename = os.path.basename(file_path)

    date_match = re.match(r'^(\d{2})-(\d{2})-(\d{4})\.txt$', filename)
    file_date  = ""
    if date_match:
        mm, dd, yyyy = date_match.groups()
        file_date    = f"{yyyy}-{mm}-{dd}"

    try:
        with open(file_path, "r") as f:
            content = f.read()
    except IOError:
        return entries

    # Split content into blocks on entry delimiters
    blocks = re.split(r'(?=--- (?:Initial Entry|Entry) at)', content)

    for block in blocks:
        if not block.strip():
            continue

        # Drop the outer file-level "--- Log for … ---" header
        block = re.sub(r'^--- Log for[^\n]*\n', '', block).strip()
        if not block:
            continue

        # Extract timestamp from the entry header line
        time_match = re.match(r'--- (?:Initial Entry|Entry) at (\d{2}:\d{2}(?::\d{2})?)', block)
        entry_time = time_match.group(1) if time_match else ""

        # Remove the entry header line
        body_block = re.sub(r'^---[^\n]*\n', '', block).strip()
        lines      = body_block.split("\n")

        subject    = lines[0].strip() if lines else ""
        tags       = []
        body_lines = []

        for line in lines[1:]:
            if line.lower().startswith("tags:"):
                tag_str = line[5:].strip()   # Everything after "Tags:"
                tags    = [t.strip() for t in tag_str.split(",") if t.strip()]
            else:
                body_lines.append(line)

        # Strip shorthand tag notation from the subject (e.g. "My subject  [wrk]")
        subject_clean = re.sub(r'\s*\[[\w,\s]+\]\s*$', '', subject).strip()

        entries.append({
            "date":    file_date,
            "time":    entry_time,
            "subject": subject_clean,
            "tags":    tags,
            "body":    "\n".join(body_lines).strip(),
        })

    return entries


def collect_entries_in_range(journal_dir, start_date, end_date):
    """
    Walks all log files in journal_dir and returns parsed entries whose
    file date falls within [start_date, end_date] (both inclusive).
    start_date and end_date are datetime.date objects.
    """
    all_files = collect_log_files(journal_dir)
    results   = []

    for file_path in all_files:
        filename   = os.path.basename(file_path)
        date_match = re.match(r'^(\d{2})-(\d{2})-(\d{4})\.txt$', filename)
        if not date_match:
            continue
        mm, dd, yyyy = date_match.groups()
        try:
            file_date = datetime.date(int(yyyy), int(mm), int(dd))
        except ValueError:
            continue
        if start_date <= file_date <= end_date:
            results.extend(parse_log_file(file_path))

    return results


def write_export_markdown(entries, journal_name, start_date, end_date, export_path):
    """
    Writes a Markdown-formatted export.
    Best for: pasting into AI chat, generating readable reports, sharing.
    """
    now_str   = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    range_str = f"{start_date}  to  {end_date}"

    with open(export_path, "w") as f:
        f.write(f"# Log Export — {journal_name}\n\n")
        f.write(f"**Date range:** {range_str}  \n")
        f.write(f"**Generated:**  {now_str}  \n")
        f.write(f"**Entries:**    {len(entries)}  \n\n")
        f.write("---\n\n")

        current_date = None
        for entry in entries:
            if entry["date"] != current_date:
                current_date = entry["date"]
                try:
                    d = datetime.datetime.strptime(entry["date"], "%Y-%m-%d")
                    f.write(f"## {d.strftime('%A, %B %d, %Y')}\n\n")
                except ValueError:
                    f.write(f"## {entry['date']}\n\n")

            f.write(f"### {entry['time']}  —  {entry['subject']}\n")
            if entry["tags"]:
                f.write(f"**Tags:** {', '.join(entry['tags'])}  \n")
            f.write(f"\n{entry['body']}\n\n")
            f.write("---\n\n")


def write_export_json(entries, journal_name, start_date, end_date, export_path):
    """
    Writes a JSON-formatted export.
    Best for: programmatic analysis, RAG pipelines, structured data queries.
    """
    data = {
        "journal":     journal_name,
        "date_range":  {"from": str(start_date), "to": str(end_date)},
        "exported":    datetime.datetime.now().isoformat(),
        "entry_count": len(entries),
        "entries":     entries,
    }
    with open(export_path, "w") as f:
        json.dump(data, f, indent=2)


def write_export_plaintext(entries, journal_name, start_date, end_date, export_path):
    """
    Writes a clean plain-text export.
    Best for: universal sharing, email attachments, minimal-formatting environments.
    """
    now_str   = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    range_str = f"{start_date} to {end_date}"

    with open(export_path, "w") as f:
        f.write(f"LOG EXPORT — {journal_name.upper()}\n")
        f.write(f"Date range : {range_str}\n")
        f.write(f"Generated  : {now_str}\n")
        f.write(f"Entries    : {len(entries)}\n")
        f.write("=" * 60 + "\n")

        current_date = None
        for entry in entries:
            if entry["date"] != current_date:
                current_date = entry["date"]
                try:
                    d = datetime.datetime.strptime(entry["date"], "%Y-%m-%d")
                    f.write(f"\n{'=' * 60}\n")
                    f.write(f"  {d.strftime('%A, %B %d, %Y')}\n")
                    f.write(f"{'=' * 60}\n")
                except ValueError:
                    f.write(f"\n{'=' * 60}\n  {entry['date']}\n{'=' * 60}\n")

            f.write(f"\n  [{entry['time']}] {entry['subject']}\n")
            if entry["tags"]:
                f.write(f"  Tags: {', '.join(entry['tags'])}\n")
            f.write(f"\n{textwrap.indent(entry['body'], '  ')}\n")
            f.write("\n" + "-" * 60 + "\n")


def export_logs(journal_dir, master_folder):
    """
    Export wizard:
      1. Choose scope (date range or all)
      2. Choose format (Markdown, JSON, plain text)
      3. Compile and write the export file to _exports/
    """
    journal_name = os.path.basename(journal_dir)
    clear_and_header(journal_name)
    print("--- Export Logs ---\n")
    print("  1. Export a date range")
    print("  2. Export ALL  (! may take a moment for large libraries)")
    print("  0. Cancel\n")

    scope_choice = v.get_integer("Choice: ")

    if scope_choice == 0:
        return

    elif scope_choice == 1:
        print("\n  Enter date range (MM-DD-YYYY):")
        while True:
            start_str = v.get_string("  Start date: ").strip()
            try:
                start_date = datetime.datetime.strptime(start_str, "%m-%d-%Y").date()
                break
            except ValueError:
                print("  Invalid format — please use MM-DD-YYYY.")
        while True:
            end_str = v.get_string("  End date:   ").strip()
            try:
                end_date = datetime.datetime.strptime(end_str, "%m-%d-%Y").date()
                if end_date >= start_date:
                    break
                print("  End date must be on or after the start date.")
            except ValueError:
                print("  Invalid format — please use MM-DD-YYYY.")

    elif scope_choice == 2:
        all_files = collect_log_files(journal_dir)
        print(f"\n  ! This will compile ALL {len(all_files)} log file(s) in '{journal_name}'.")
        print("    For large libraries this may take a moment.")
        print("    The resulting file could be quite large.\n")
        confirm = v.get_y_or_n("  Continue with full export? (y/n): ")
        if not confirm:
            print("  Export cancelled.")
            pause()
            return
        start_date = datetime.date(2000, 1, 1)
        end_date   = datetime.date.today()

    else:
        print("  Invalid choice.")
        pause()
        return

    # --- Format selection ---
    clear_and_header(journal_name)
    print("--- Choose Export Format ---\n")
    print("  1. Markdown (.md)")
    print("     Best for: Pasting into AI chat, generating readable reports,")
    print("     sharing with others. Preserves structure visually.\n")
    print("  2. JSON (.json)")
    print("     Best for: Programmatic analysis, RAG pipelines, structured")
    print("     queries, feeding data processing tools.\n")
    print("  3. Plain Text (.txt)")
    print("     Best for: Universal sharing, email attachments, simple")
    print("     reading — works in any application.\n")
    print("  0. Cancel")

    fmt_choice = v.get_integer("\nFormat: ")

    if fmt_choice == 0:
        return
    if fmt_choice not in (1, 2, 3):
        print("  Invalid format choice.")
        pause()
        return

    # --- Gather entries ---
    print("\n  Gathering entries...")
    entries = collect_entries_in_range(journal_dir, start_date, end_date)

    if not entries:
        print("  No entries found in that date range.")
        pause()
        return

    # --- Build export file path ---
    now_stamp   = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    ext_map     = {1: ".md", 2: ".json", 3: ".txt"}
    export_name = f"export_{now_stamp}{ext_map[fmt_choice]}"
    exports_dir = get_exports_folder(master_folder)
    export_path = os.path.join(exports_dir, export_name)

    # --- Write the export ---
    try:
        if fmt_choice == 1:
            write_export_markdown(entries, journal_name, start_date, end_date, export_path)
        elif fmt_choice == 2:
            write_export_json(entries, journal_name, start_date, end_date, export_path)
        else:
            write_export_plaintext(entries, journal_name, start_date, end_date, export_path)

        print(f"\n  Export complete!")
        print(f"  {len(entries)} entries written to:")
        print(f"  {export_path}")
    except IOError as e:
        print(f"\n  Error writing export: {e}")

    pause()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    clear_screen()
    print_full_header()
    welcome_message()

    # 1. Ensure master folder and all subfolders exist
    master_folder = get_master_folder()
    if master_folder is None:
        print("Could not initialise logger directories. Exiting.")
        return

    # 2. Migrate old files to the current folder structure
    migrate_to_new_structure(master_folder)

    # 3. Archive last month's activity log if needed
    check_and_archive_activity_log(master_folder)

    # 4. Let the user pick or create a journal directory
    journal_dir = select_or_create_directory(master_folder)
    if journal_dir is None:
        end_journal()
        return

    journal_name = os.path.basename(journal_dir)

    # 5. Migrate any loose legacy files into month subfolders
    migrate_existing_logs(journal_dir)

    # 6. Main menu loop
    while True:
        clear_and_full_header(journal_name)
        print("--- Main Menu ---\n")
        print("  1. Make a new log entry / Update today's log")
        print("  2. Search logs")
        print("  3. View a past log entry")
        print("  4. Manage tags")
        print("  5. Export logs")
        print("  6. Exit")

        choice = v.get_integer("\nEnter your choice: ")

        if choice == 1:
            handle_log_entry(journal_dir, master_folder)
        elif choice == 2:
            search_logs(journal_dir, master_folder)
        elif choice == 3:
            view_past_logs(journal_dir)
        elif choice == 4:
            manage_tags_menu(master_folder, journal_name)
        elif choice == 5:
            export_logs(journal_dir, master_folder)
        elif choice == 6:
            clear_screen()
            end_journal()
            break
        else:
            print("\n  Invalid choice. Please enter 1–6.")
            pause("Press Enter to continue...")


# --- Run the application ---
if __name__ == "__main__":
    main()
