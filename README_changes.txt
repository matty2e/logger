================================================================================
  L O G G E R  //  README — Change Log
  An EmptyDarkMode Program
  Session: May 13, 2026
================================================================================

This document describes every change made to logger.py during this session,
along with a brief rationale for each decision.

valid.py was not modified — all changes live in logger.py.

--------------------------------------------------------------------------------
1. COMPACT PERSISTENT HEADER
--------------------------------------------------------------------------------

  What changed:
    - Added print_header(journal_name) function.
      Prints a 2-line header at the top of every screen:

        L O G G E R  //  [ my-journal ]  |  Wed, May 13 2026
        ====================================================

      Line 1: App name, active journal, and today's date.
      Line 2: Underline rule (length matches line 1 automatically).

    - Added clear_and_header(journal_name) helper.
      Combines clear_screen() + print_header() into one call.
      Replaces all standalone clear_screen() calls throughout the app.

    - The original large ASCII splash art (8 lines) is retired.
      The compact header IS the persistent app identity on every screen.

    - On the very first launch screen, a brief welcome line is shown
      below the header before the directory selection menu appears.

  Why:
    - Gives the app a continuous visual identity on every screen
      without crowding action screens (entry writing, search results)
      with large decorative art.
    - Plain ASCII only (=, /, |) — renders correctly in every terminal,
      IDE console, and remote session without requiring Unicode support.

--------------------------------------------------------------------------------
2. CONSISTENT MENU CLEARING
--------------------------------------------------------------------------------

  What changed:
    - Every menu transition now calls clear_and_header() immediately
      after a valid choice is registered.
    - All ad-hoc clear_screen() calls throughout the codebase replaced
      with clear_and_header() so the header is always present.
    - Screen clears happen at the START of the next screen, not the
      end of the current action, keeping output readable until the
      user presses Enter.

  Why:
    - Eliminates the inconsistent mix of cleared and un-cleared
      transitions that made the app feel patchy.
    - Ensures the header is always the first thing visible after
      any navigation event.

--------------------------------------------------------------------------------
3. SUBJECT CHARACTER COUNTER
--------------------------------------------------------------------------------

  What changed:
    - get_entry_subject() now shows a character counter after each
      input attempt:

        > 12/25 chars  (13 remaining)    <- within limit, accepted
        x 27/25 chars  (2 over limit — please shorten it)  <- retry

    - This is a post-input counter (displayed after pressing Enter),
      which works universally without requiring curses or readline.
      A live counter would require non-standard terminal libraries
      that break in IDE consoles and remote environments.

  Why:
    - Gives clear, immediate feedback on how much subject space
      remains, so users can self-correct without guessing.

--------------------------------------------------------------------------------
4. TAG SYSTEM
--------------------------------------------------------------------------------

  What changed:

  a) Tag library (_tags_config.json):
    - A new file _tags_config.json is created in logger_directories/
      on first use of the tag system.
    - Stores a list of personal tags, each with a full name and
      a 2-4 character shorthand:
        [{"name": "work", "short": "wrk"}, ...]
    - load_tags() and save_tags() handle reading/writing this file.

  b) Tag selection when writing an entry:
    - select_tags_for_entry() presents the tag list after the subject
      prompt. The user picks up to 3 tags by number, or presses
      Enter to skip tagging entirely.

  c) Tag format in log files:
    - Subject line gets the shorthand appended inline:
        Meeting prep  [wrk, dea]
    - A Tags: line is written immediately below the subject:
        Tags: work, idea
    - This keeps log files human-readable while also being
      machine-parseable (for search and export).

  d) Manage Tags menu (option 4 in main menu):
    - manage_tags_menu() lets you view, add, and remove tags.
    - Adding: prompts for a full name and shorthand; rejects
      duplicates on either field.
    - Removing: confirms before deletion; notes that existing
      log entries using the removed tag are NOT retroactively
      changed (the text stays in the file).

  e) Tag log (_logs/_tag_log.txt):
    - Every addition or removal is recorded in the tag log:
        2026-05-13 | 14:30:00 | ADDED    | work (wrk)
        2026-05-13 | 14:35:00 | REMOVED  | health (hlt)
    - Provides an auditable history of your tag library over time.

  f) Search updated:
    - search_logs() now offers two modes:
        1. Search by keyword (original behaviour, preserved)
        2. Search by tag (new — scans Tags: lines for the
           selected tag and shows surrounding context)

  Why:
    - Tags give entries a queryable category layer without breaking
      the plain-text, human-readable log format.
    - Shorthand in the subject line enables quick visual scanning
      of past entries without opening each file.
    - The managed list prevents tag sprawl and typos.

--------------------------------------------------------------------------------
5. FOLDER STRUCTURE REORGANISATION
--------------------------------------------------------------------------------

  What changed:

  OLD structure:
    logger_directories/
    |-- _archive/
    |   `-- _activity_log_YYYY-MM.txt
    |-- _activity_log.txt
    `-- my-journal/
        `-- 2026-05/
            `-- 05-13-2026.txt

  NEW structure:
    logger_directories/
    |-- _logs/
    |   |-- _activity_archive/
    |   |   `-- _activity_log_YYYY-MM.txt
    |   |-- _activity_log.txt
    |   `-- _tag_log.txt
    |-- _exports/
    |-- _tags_config.json
    `-- my-journal/
        `-- 2026-05/
            `-- 05-13-2026.txt

  Automatic migration (migrate_to_new_structure()):
    - Runs silently on every launch.
    - Detects and moves _activity_log.txt from master root -> _logs/.
    - Detects and moves _archive/ contents -> _logs/_activity_archive/,
      then removes the old empty _archive/ folder.
    - Safe no-op if already on the new structure.
    - Reports what was moved; prompts user to press Enter to continue.

  Naming changes:
    - _archive/  renamed to  _activity_archive/  (inside _logs/)
      to make the naming convention consistent and self-describing.

  Directory selection hides system folders:
    - _logs/ and _exports/ are excluded from the journal picker menu
      so they never appear as selectable journal directories.

  Why:
    - Separates user journal content from system/operational files.
    - All log files (_activity_log, _tag_log, archived logs) live
      together in _logs/ — one place to look for housekeeping data.
    - _exports/ keeps generated exports separate from live logs.
    - The rename from _archive to _activity_archive makes the
      folder's purpose unambiguous.

--------------------------------------------------------------------------------
6. EXPORT SYSTEM
--------------------------------------------------------------------------------

  What changed:
    - New option 5: Export Logs in the main menu.
    - export_logs() runs a two-step wizard:

      Step 1 — Scope:
        1. Date range (MM-DD-YYYY start and end prompts)
        2. Export all — shows a warning with the file count
           and asks for confirmation before proceeding.

      Step 2 — Format (each option shows a descriptor):
        1. Markdown (.md)
           Best for pasting into AI chat, generating reports,
           sharing with others. Preserves structure visually.

        2. JSON (.json)
           Best for programmatic analysis, RAG pipelines,
           structured queries, data processing tools.

        3. Plain Text (.txt)
           Best for universal sharing, email attachments,
           simple reading — works in any application.

    - parse_log_file() parses each .txt log file into structured
      entry dicts: { date, time, subject, tags, body }.
    - collect_entries_in_range() filters entries by date.
    - write_export_markdown / _json / _plaintext write the output.

    - Exports are saved to:
        logger_directories/_exports/export_YYYY-MM-DD_HHMM.{md|json|txt}
      The timestamp in the filename prevents collisions and makes
      exports easy to identify and sort chronologically.

    - Tags are included in all three export formats.

  Why:
    - Enables weekly/monthly summaries, manager updates, care
      provider reports, and AI-assisted log analysis.
    - Three format options cover the widest range of downstream use
      cases without requiring external libraries.
    - The "export all" warning prevents accidental large operations
      in established journals with many months of entries.

--------------------------------------------------------------------------------
NEW FILES & FOLDERS CREATED BY THIS SESSION
--------------------------------------------------------------------------------

  ~/Documents/logger_directories/
    _logs/                      <- new folder (all log files live here)
    _logs/_activity_archive/    <- renamed + relocated (was _archive/)
    _logs/_activity_log.txt     <- relocated (was in master root)
    _logs/_tag_log.txt          <- new (tag addition/removal history)
    _exports/                   <- new (all export files live here)
    _tags_config.json           <- new (your personal tag library)

  ~/Desktop/Python Project/
    logger.py                   <- updated main application
    README_changes.txt          <- this file
    README_walkthrough.txt      <- user guide and app walkthrough

--------------------------------------------------------------------------------
FUNCTIONS ADDED / CHANGED — QUICK REFERENCE
--------------------------------------------------------------------------------

  NEW functions:
    print_header(journal_name)          Header display
    clear_and_header(journal_name)      Clear + header combined
    get_logs_folder(master_folder)      Path helper
    get_archive_folder(master_folder)   Path helper (new location)
    get_exports_folder(master_folder)   Path helper
    get_activity_log_path(...)          Path helper (new location)
    get_tag_log_path(...)               Path helper
    get_tag_config_path(...)            Path helper
    migrate_to_new_structure(...)       One-time structural migration
    load_tags(master_folder)            Tag library reader
    save_tags(master_folder, tags)      Tag library writer
    log_tag_change(...)                 Tag audit logger
    select_tags_for_entry(...)          Interactive tag picker
    manage_tags_menu(...)               Tag management screen
    parse_log_file(file_path)           Log file parser for export
    collect_entries_in_range(...)       Date-filtered entry collector
    write_export_markdown(...)          Markdown export writer
    write_export_json(...)              JSON export writer
    write_export_plaintext(...)         Plain text export writer
    export_logs(journal_dir, ...)       Export wizard

  MODIFIED functions:
    get_master_folder()         Now creates _logs/, _activity_archive/, _exports/
    get_entry_subject()         Added post-input character counter
    create_log_file()           Added tag_short and tag_full_list parameters
    append_entry_to_file()      Added tag_short and tag_full_list parameters
    handle_log_entry()          Calls tag selector; passes tags to write helpers
    search_logs()               New keyword/tag mode picker; tag search added
    select_or_create_directory()  Hides _logs/ and _exports/ from picker
    main()                      Calls migrate_to_new_structure(); new menu options

================================================================================
  End of Change Log
================================================================================
