# TODO List

A simple Django web application for managing tasks and tags.

## Features

- View tasks ordered from **Not done** to **Done**, and from newest to oldest
- Create, update, and delete tasks (with optional deadline and multiple tags)
- Toggle task status between **Complete** and **Undo**
- Create, update, and delete tags

## Installation & Setup

1. Clone the repository and switch to the `dev` branch:
   ```bash
   git clone https://github.com/sidornazik/todo-list.git
   cd todo-list
   git checkout dev
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
   *(On macOS/Linux: `source venv/bin/activate`)*

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root based on `.env.sample`:
   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   ```

5. Apply migrations:
   ```bash
   python manage.py migrate
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

7. Open `http://127.0.0.1:8000/` in your browser.