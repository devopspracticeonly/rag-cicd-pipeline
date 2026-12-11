
import os

# Project root directory
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

# Output file
OUTPUT_FILE = os.path.join(ROOT_DIR, "consolidated_code.txt")

# File extensions to include
INCLUDE_EXTENSIONS = {
    ".py", ".js", ".jsx", ".ts", ".tsx",
    ".html", ".css", ".scss",
    ".json", ".yaml", ".yml",
    ".sh", ".ps1",
    ".xml", ".toml", ".ini",
    ".sql", ".md"
}

# Important files without extensions
INCLUDE_FILES = {
    "Dockerfile",
    "Jenkinsfile",
    "Makefile",
    "Procfile",
    ".dockerignore"
}

# Directories to skip
EXCLUDE_DIRS = {
    ".git",
    "node_modules",
    "venv",
    ".venv",
    "__pycache__",
    "dist",
    "build",
    ".next",
    "coverage",
    ".idea"
}

# Files to skip
EXCLUDE_FILES = {
    ".env",
    "consolidated_code.txt",
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml"
}

def consolidate_code():
    total_files = 0

    with open(OUTPUT_FILE, "w", encoding="utf-8") as output:

        for current_root, dirs, files in os.walk(ROOT_DIR):

            # Exclude unnecessary directories
            dirs[:] = [
                d for d in dirs
                if d not in EXCLUDE_DIRS
            ]

            for filename in sorted(files):

                if filename in EXCLUDE_FILES:
                    continue

                extension = os.path.splitext(filename)[1].lower()

                if (
                    extension not in INCLUDE_EXTENSIONS
                    and filename not in INCLUDE_FILES
                ):
                    continue

                file_path = os.path.join(current_root, filename)

                relative_path = os.path.relpath(
                    file_path, ROOT_DIR
                )

                try:
                    with open(
                        file_path, "r", encoding="utf-8"
                    ) as source:

                        content = source.read()

                    output.write("\n")
                    output.write("=" * 80 + "\n")
                    output.write(f"FILE PATH: {relative_path}\n")
                    output.write("=" * 80 + "\n\n")
                    output.write(content)
                    output.write("\n\n")

                    total_files += 1

                    print(f"Added: {relative_path}")

                except (UnicodeDecodeError, OSError) as error:
                    print(f"Skipped: {relative_path} - {error}")

    print("\nConsolidation completed!")
    print(f"Total files: {total_files}")
    print(f"Output: {OUTPUT_FILE}")


if __name__ == "__main__":
    consolidate_code()
