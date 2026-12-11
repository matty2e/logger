Why I Built This & How I Use It

I constructed Logger to keep a rapid, distraction-free record of my daily activities. A few of my primary use cases include:
• Work Tracking: Recording daily tasks and milestones to compile weekly reports for managers with ease.
• Life Management: Remaining aware of special events, family matters, and personal notes.
• Privacy-First: Maintaining complete ownership of my data locally rather than relying on external services.

Highlighted Features
Zero Dependencies: It operates entirely on Python 3.7+ using only standard library modules, meaning no third-party packages or complex setup are required.
Multi-Journal Support: You can maintain completely separate journal directories, such as "work" or "personal," ensuring that content never mixes.
Smart Tagging System: Entries can be categorized with up to three tags; these tags use shorthand brackets in subject lines for rapid visual scanning and full names for thorough searching.
Flexible Exporting: You can compile logs by date range or export everything into Markdown (ideal for AI summarization and reporting), JSON (useful for programmatic analysis), or Plain Text.
Automated Organization: The system automatically manages folder structures, monthly subfolders, and background migrations upon launch.

Quick Start
Make sure logger.py and valid.py are located in the same directory.
Open your terminal and run:
python3 logger.py
The application will automatically establish its directory structure in ~/Documents/logger_directories/ and guide you through selecting or creating a journal.
