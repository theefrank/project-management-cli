# Python Project Management CLI Tool

## Features

- Add Users
- List Users
- Add Projects
- Add Tasks
- Complete Tasks
- JSON Data Persistence
- Rich Table Display
- Unit Testing

## Installation

```bash
pip install -r requirements.txt
```

## Run

Add User

```bash
python main.py add-user --name "Alex" --email "alex@gmail.com"
```

List Users

```bash
python main.py list-users
```

Add Project

```bash
python main.py add-project \
--user "Alex" \
--title "CLI Tool" \
--description "Python CLI Project" \
--due_date "2026-12-01"
```

## Testing

```bash
pytest
```