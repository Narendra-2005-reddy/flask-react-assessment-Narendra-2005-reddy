# Task and Comment Management API

This is a Flask backend API for managing tasks and comments with full CRUD operations.

## Setup

### 1. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## Running Tests

```bash
python -m pytest test_api.py -v
# or
python -m unittest test_api.py -v
```

## API Endpoints

### Tasks
- `GET /api/tasks` - Get all tasks
- `GET /api/tasks/<id>` - Get a specific task
- `POST /api/tasks` - Create a new task
- `PUT /api/tasks/<id>` - Update a task
- `DELETE /api/tasks/<id>` - Delete a task

### Comments (CRUD API)
- `GET /api/tasks/<task_id>/comments` - Get all comments for a task
- `GET /api/tasks/<task_id>/comments/<comment_id>` - Get a specific comment
- `POST /api/tasks/<task_id>/comments` - Create a new comment
- `PUT /api/tasks/<task_id>/comments/<comment_id>` - Update a comment
- `DELETE /api/tasks/<task_id>/comments/<comment_id>` - Delete a comment

## Example Usage

### Create a task
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "My Task", "description": "Task description", "status": "pending"}'
```

### Create a comment
```bash
curl -X POST http://localhost:5000/api/tasks/1/comments \
  -H "Content-Type: application/json" \
  -d '{"content": "This is a comment"}'
```

### Update a comment
```bash
curl -X PUT http://localhost:5000/api/tasks/1/comments/1 \
  -H "Content-Type: application/json" \
  -d '{"content": "Updated comment"}'
```

### Delete a comment
```bash
curl -X DELETE http://localhost:5000/api/tasks/1/comments/1
```
