from pathlib import Path

def load_code_files(repo_path):
    chunks = []

    for file in Path(repo_path).rglob("*.py"):
        try:
            content = file.read_text(
                encoding="utf-8"
            )

            chunks.append({
                "path": str(file),
                "code": content
            })

        except:
            pass

    return chunks