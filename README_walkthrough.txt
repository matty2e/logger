================================================================================
  L O G G E R  //  User Guide & Walkthrough
  An EmptyDarkMode Program
================================================================================

  A personal journaling and log management app built in Python.
  Stores all entries as plain-text files on your local machine —
  no accounts, no cloud, no subscriptions.

================================================================================
TABLE OF CONTENTS
================================================================================

  1.  Requirements & Setup
  2.  How to Run the App
  3.  Folder Structure
  4.  First Launch — What Happens
  5.  Main Menu — Overview
  6.  Option 1: Make a New Log Entry / Update Today's Log
  7.  Option 2: Search Logs
  8.  Option 3: View a Past Log Entry
  9.  Option 4: Manage Tags
  10. Option 5: Export Logs
  11. Tag System — In Depth
  12. Export System — In Depth
  13. Log File Format
  14. Tips & Best Practices
  15. Troubleshooting

================================================================================
1. REQUIREMENTS & SETUP
================================================================================

  Requirements:
    - Python 3.7 or later
    - No third-party packages required (uses stdlib only: os, re, json,
      datetime, textwrap)

  Files needed in the same folder:
    - logger.py    (main application)
    - valid.py     (input validation helpers — must be in the same directory)

  No installation or configuration needed. The app creates all its own
  folders on first run.

================================================================================
2. HOW TO RUN THE APP
================================================================================

  From a terminal, navigate to the folder containing logger.py and run:

    python3 logger.py

  Or in an IDE (PyCharm, VS Code, etc.), open logger.py and run it directly.

  The app runs entirely in the terminal / console window.
  No GUI is required.

================================================================================
3. FOLDER STRUCTURE
================================================================================

  The app manages its own folder tree inside ~/Documents/logger_directories/.
  You never need to touch these folders manually — the app handles everything.

  ~/Documents/logger_directories/
  |
  |-- _logs/                          <- All system log files live here
  |   |
  |   |-- _activity_archive/          <- Archived monthly activity logs
  |   |   `-- _activity_log_YYYY-MM.txt
  |   |
  |   |-- _activity_log.txt           <- Running log of every entry written
  |   `-- _tag_log.txt                <- History of tag additions/removals
  |
  |-- _exports/                       <- All exported files live here
  |   `-- export_YYYY-MM-DD_HHMM.md  <- Example export file
  |
  |-- _tags_config.json               <- Your personal tag library
  |
  `-- [your-journal-name]/            <- One folder per journal directory
      |
      |-- 2026-05/                    <- One subfolder per month (YYYY-MM)
      |   |-- 05-01-2026.txt          <- One file per day (MM-DD-YYYY.txt)
      |   `-- 05-13-2026.txt
      |
      `-- 2026-06/
          `-- 06-01-2026.txt

  Notes:
    - You can have multiple journal directories (e.g. "work", "personal",
      "health"). Each is a separate folder with its own month subfolders.
    - The app never mixes content between journal directories.
    - System folders (_logs, _exports) are hidden from the journal picker.
    - Tags and exports are shared across all journal directories since they
      live at the master folder level.

================================================================================
4. FIRST LAUNCH — WHAT HAPPENS
================================================================================

  On every launch, the app runs through these steps automatically:

  a) Creates all required folders if they don't exist yet.
     (logger_directories/, _logs/, _logs/_activity_archive/, _exports/)

  b) Runs the structural migration (one-time, silent if nothing to do).
     If you were using an older version of the app, it will automatically:
       - Move _activity_log.txt from the master root into _logs/
       - Move the old _archive/ folder into _logs/_activity_archive/
         (and rename it in the process)
     You'll see a brief summary and be asked to press Enter to continue.

  c) Archives last month's activity log if a new month has started.
     The old log is moved to _logs/_activity_archive/ with a dated name.

  d) Shows the journal directory picker so you can choose where to log.

  e) Runs the log file migration (one-time per journal, silent if nothing to do).
     If you have .txt files loose in the journal root from an older version,
     they're moved into the correct YYYY-MM/ month subfolder automatically.

  f) Shows the main menu.

================================================================================
5. MAIN MENU — OVERVIEW
================================================================================

  After selecting a journal directory, the main menu appears:

    L O G G E R  //  [ my-journal ]  |  Wed, May 13 2026
    ======================================================

    --- Main Menu ---

      1. Make a new log entry / Update today's log
      2. Search logs
      3. View a past log entry
      4. Manage tags
      5. Export logs
      6. Exit

  The header on every screen shows:
    - The app name
    - The active journal directory name
    - Today's date

================================================================================
6. OPTION 1: MAKE A NEW LOG ENTRY / UPDATE TODAY'S LOG
================================================================================

  This is the main writing option.

  Flow:
    a) You're prompted for a subject line (max 25 characters).
       After typing and pressing Enter, you'll see a character counter:

         > 12/25 chars  (13 remaining)      <- accepted
         x 27/25 chars  (2 over — shorten)  <- try again

    b) You're shown your tag list and can pick up to 3 tags by number,
       or press Enter to skip tagging.

    c) You're prompted to type your entry text (no length limit).

    d) The app checks whether a log file for today already exists.
       - If no file exists: a new file is created for today's date.
       - If a file exists: today's existing content is shown first,
         then your new entry is appended to the same file.

  Log file naming: MM-DD-YYYY.txt  (e.g. 05-13-2026.txt)
  Stored in: logger_directories/[journal]/YYYY-MM/

  The entry is also recorded in _logs/_activity_log.txt with
  a timestamp and subject, for quick reference later.

================================================================================
7. OPTION 2: SEARCH LOGS
================================================================================

  Search all .txt log files in the active journal directory.

  Two search modes:

  1. Search by keyword
     - Case-insensitive text search across all log files and entries.
     - Shows the relative file path and matching line numbers.
     - Example: searching "meeting" finds every line containing "meeting"
       across all months.

  2. Search by tag
     - Select a tag from your managed tag library.
     - Finds all entries tagged with that tag (matches the "Tags:" line).
     - Shows the surrounding context (entry header + nearby lines) for
       each match, not just the Tags: line itself.

  Tip: If you haven't set up any tags yet, mode 2 will prompt you to
  add tags via option 4: Manage Tags first.

================================================================================
8. OPTION 3: VIEW A PAST LOG ENTRY
================================================================================

  Displays all available log files grouped by month, oldest first.

  Example:

    --- Available Log Entries ---

      April 2026
      ==========
        1. 04-01-2026
        2. 04-15-2026

      May 2026
      ========
        3. 05-01-2026
        4. 05-13-2026

  Enter the number of the entry you'd like to read, or 0 to cancel.
  The full file contents are displayed on a clean screen.

================================================================================
9. OPTION 4: MANAGE TAGS
================================================================================

  Your personal tag library is stored in _tags_config.json at the
  master folder level. It's shared across all journal directories.

  The manage tags screen shows your current tags:

    --- Manage Tags ---

      Your tags:
        1. work    [wrk]
        2. health  [hlt]
        3. idea    [dea]

      a. Add a tag
      r. Remove a tag
      0. Back to main menu

  Adding a tag:
    - Enter a full name (e.g. "personal")
    - Enter a shorthand of 2-4 characters (e.g. "per")
    - The app rejects duplicates on both the name and shorthand.

  Removing a tag:
    - Enter the number of the tag to remove.
    - The app asks for confirmation before deleting.
    - IMPORTANT: Removing a tag from the library does NOT change
      any existing log entries that used that tag. The text in the
      .txt files is permanent — only the library list is updated.

  All additions and removals are recorded in _logs/_tag_log.txt:
    2026-05-13 | 14:30:00 | ADDED    | work (wrk)
    2026-05-13 | 15:00:00 | REMOVED  | health (hlt)

================================================================================
10. OPTION 5: EXPORT LOGS
================================================================================

  Compiles log entries into a single file for sharing, reporting,
  or AI-assisted analysis.

  Step 1 — Choose scope:
    1. Date range: enter a start and end date (MM-DD-YYYY format).
    2. Export all: compiles every entry in the journal.
       A warning is shown with the file count before proceeding.

  Step 2 — Choose format:
    1. Markdown (.md)     — Best for AI chat and readable reports
    2. JSON (.json)       — Best for programmatic analysis and pipelines
    3. Plain Text (.txt)  — Best for email and universal sharing

  Output:
    Saved to: logger_directories/_exports/export_YYYY-MM-DD_HHMM.{ext}
    The timestamp in the filename prevents collisions and keeps
    exports sorted chronologically in Finder.

  Tags are included in all three export formats.

  See Section 12 for more detail on export formats and use cases.

================================================================================
11. TAG SYSTEM — IN DEPTH
================================================================================

  Tags give your entries a queryable category layer while keeping
  the log files human-readable plain text.

  How tags appear in a log file:

    --- Entry at 14:32:01 ---
    Meeting prep  [wrk, dea]
    Tags: work, idea
    Discussed Q3 roadmap with the team. Key action items: update the
    spec by Friday, schedule review for next Tuesday.

  The subject line gets the shorthand tag(s) in brackets — making it
  easy to scan a file visually at a glance.

  The "Tags:" line immediately below uses the full tag names, which
  is what the tag search and export parser look for.

  Rules:
    - Up to 3 tags per entry.
    - Tags are optional — press Enter at the tag prompt to skip.
    - Shorthand is 2-4 characters (you define it when adding the tag).
    - You can add new tags at any time via option 4.

  Good tagging practices:
    - Keep your library small and meaningful (5-15 tags is ideal).
    - Use tags for broad categories, not specifics.
      Good: work, health, idea, personal, finance
      Avoid: mondaymeeting, drvisit042026 (those are subjects, not tags)
    - Consistent tagging over time makes search and exports much more
      useful for generating summaries and reports.

================================================================================
12. EXPORT SYSTEM — IN DEPTH
================================================================================

  FORMAT COMPARISON:

  Markdown (.md)
  --------------
  Human-readable and structured. Renders beautifully in any Markdown
  viewer or AI chat interface. Ideal for:
    - Pasting into Claude, ChatGPT, or other AI tools to ask questions
      about your logs, generate summaries, or draft reports.
    - Weekly/monthly reports for managers or care providers.
    - Archiving entries in a readable, shareable format.

  Example (excerpt):
    ## Wednesday, May 13, 2026

    ### 14:32  —  Meeting prep
    **Tags:** work, idea

    Discussed Q3 roadmap with the team...

  JSON (.json)
  ------------
  Fully structured data. Every entry is a JSON object with typed fields.
  Ideal for:
    - Feeding into a RAG (Retrieval-Augmented Generation) pipeline.
    - Programmatic analysis with Python, JavaScript, or other tools.
    - Importing into data visualisation or note-taking apps.
    - Any workflow where you need to process entries individually.

  Example (excerpt):
    {
      "date": "2026-05-13",
      "time": "14:32:01",
      "subject": "Meeting prep",
      "tags": ["work", "idea"],
      "body": "Discussed Q3 roadmap with the team..."
    }

  Plain Text (.txt)
  -----------------
  Clean, minimal, no special formatting. Ideal for:
    - Emailing to a manager, care provider, or colleague.
    - Pasting into any application that doesn't handle Markdown.
    - Simple archiving with no viewer dependency.
    - Printing.

  EXPORT TIPS:
    - For a weekly manager update: export the past 7 days as Markdown,
      paste into an AI chat, and ask it to summarise as a bullet-point
      status update.
    - For a care provider visit: export the relevant date range as
      plain text and email it, or print it directly.
    - For AI analysis over a long period: use JSON and feed it to a
      script or RAG tool that can query individual entries.

================================================================================
13. LOG FILE FORMAT
================================================================================

  Every day's log is a single plain-text file named MM-DD-YYYY.txt
  stored in the YYYY-MM/ month subfolder of your journal directory.

  A file with two entries looks like this:

    --- Log for Wednesday, May 13, 2026 ---
    --- Initial Entry at 09:15 ---
    Morning check-in  [wrk]
    Tags: work
    Quick recap of yesterday's open items. Followed up on the spec
    review — still waiting on two responses.

    --- Entry at 14:32:01 ---
    Meeting prep  [wrk, dea]
    Tags: work, idea
    Discussed Q3 roadmap with the team. Key action items: update the
    spec by Friday, schedule review for next Tuesday.

  Key formatting rules (preserved from the original app):
    - First entry uses "Initial Entry at HH:MM" (no seconds).
    - Subsequent entries use "Entry at HH:MM:SS".
    - Subject line is followed immediately by the Tags: line (if any).
    - Body text is word-wrapped at 80 characters.
    - Entries are separated by a blank line.
    - Files are plain UTF-8 text — open in any text editor.

================================================================================
14. TIPS & BEST PRACTICES
================================================================================

  Journaling rhythm:
    - Aim for at least one entry per day in your active journal.
    - Use the subject line as a headline — be specific but brief.
      Good: "Q3 spec review notes"
      Avoid: "Work stuff" (too vague to search or export usefully)

  Tag discipline:
    - Tag consistently. An untagged entry won't show up in tag searches
      or tag-filtered summaries in exports.
    - Review your tag library occasionally and remove tags you no longer use.
      The tag log (_logs/_tag_log.txt) tracks your history.

  Multiple journals:
    - Use separate journal directories for clearly distinct areas of life
      (e.g. "work" and "personal") rather than relying entirely on tags.
    - Tags work best within a journal; they don't cross journals in search.

  Exports for AI:
    - Markdown exports work best for conversational AI (paste and ask).
    - Be specific in your prompt: "Summarise the work-tagged entries from
      this export into a weekly status update for my manager."
    - JSON is better when you need the AI or a script to process entries
      one at a time or filter by date/tag programmatically.

  Backups:
    - The entire logger_directories/ folder is self-contained.
    - Copy it anywhere (external drive, cloud storage) to back up all
      your journals, logs, and exports at once.
    - The files are plain text — they'll never become unreadable.

================================================================================
15. TROUBLESHOOTING
================================================================================

  "No module named valid"
    - Make sure valid.py is in the same folder as logger.py.
    - Run the script from that folder:  cd /path/to/folder && python3 logger.py

  "TERM environment variable not set" warning
    - This may appear in some IDE consoles.
    - The app uses ANSI escape codes instead of curses to avoid this,
      so the warning should not affect operation.
    - If you see it, it's coming from the console environment, not the app.

  Tags not showing in search results
    - Make sure the entry was written WITH tags selected during the entry prompt.
    - Only entries written after the tag system was added will have Tags: lines.
    - Keyword search will still find text in un-tagged entries.

  Export produces no entries
    - Check that the date range is correct (MM-DD-YYYY format, start <= end).
    - Check that log files exist in the selected journal for that date range
      by using option 3: View a past log entry.

  Old files not migrating
    - The migration looks for files named MM-DD-YYYY.txt in the journal root.
    - Files with different naming formats are skipped (a message is shown).
    - You can move them manually into the correct YYYY-MM/ subfolder.

  Activity log not archiving
    - The archive check reads the first line of _logs/_activity_log.txt.
    - If the file is empty or the first line has an unexpected format,
      archiving is skipped (to avoid data loss).
    - You can manually move the file if needed.

================================================================================
  End of User Guide
================================================================================
