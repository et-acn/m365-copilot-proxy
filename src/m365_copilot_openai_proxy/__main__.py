"""Enable `python -m m365_copilot_openai_proxy [serve|configure|...]` (bare -> tray GUI).

Lets the app run from source on machines where the signed .exe is blocked by Application Control /
Smart App Control — pulled source files carry no Mark-of-the-Web, so the interpreter runs normally.
"""

from .cli import main

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

if __name__ == "__main__":
    main()
