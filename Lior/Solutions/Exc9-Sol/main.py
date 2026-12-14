from directory import Directory

ROOT_DIR = "root"

# Main
try:
    Directory(ROOT_DIR).open()
except (KeyboardInterrupt, EOFError):
    # Ctrl+C or end of input: leave without a traceback
    print("\nBye!")



