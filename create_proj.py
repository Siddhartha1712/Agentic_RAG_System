from pathlib import Path

#current
root = Path(".")

folders_list = [
    "app/api",
    "app/core",
    "app/rag",
    "app/services",
    "data",
    "template",
    "static",
    "uploads",
    "tests"
]


files_list = [
    "app/main.py",
    "ingest_sample_kb.py",
    "run.py",
    ".env"
]

for f in folders_list:
    (root/f).mkdir(parents=True,exist_ok=True)

for f in files_list:
    (root/f).touch(exist_ok=True)


print("Project structure created successfully")