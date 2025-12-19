"""
Automated tests for Task and Comment APIs
"""
import unittest
import json
import os
from app import app, db, Task, Comment


class TaskCommentAPITestCase(unittest.TestCase):
    """Test cases for Task and Comment APIs"""
    
    def setUp(self):
        """Set up test client and database"""
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app = app
        self.client = app.test_client()
        
        with app.app_context():
            db.create_all()
    
    def tearDown(self):
        """Clean up after tests"""
        with app.app_context():
            db.session.remove()
            db.drop_all()
    
    # ========================================================================
    # Task CRUD Tests
    # ========================================================================
    
    def test_create_task(self):
        """Test creating a new task"""
        response = self.client.post('/api/tasks', 
            data=json.dumps({'title': 'Test Task', 'description': 'This is a test'}),
            content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Test Task')
        self.assertEqual(data['description'], 'This is a test')
        self.assertEqual(data['status'], 'pending')
    
    def test_create_task_missing_title(self):
        """Test creating a task without title"""
        response = self.client.post('/api/tasks',
            data=json.dumps({'description': 'No title'}),
            content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_get_all_tasks(self):
        """Test retrieving all tasks"""
        # Create test tasks
        self.client.post('/api/tasks',
            data=json.dumps({'title': 'Task 1'}),
            content_type='application/json')
        self.client.post('/api/tasks',
            data=json.dumps({'title': 'Task 2'}),
            content_type='application/json')
        
        response = self.client.get('/api/tasks')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data), 2)
    
    def test_get_single_task(self):
        """Test retrieving a single task"""
        # Create a task
        create_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Test Task'}),
            content_type='application/json')
        task_id = json.loads(create_response.data)['id']
        
        response = self.client.get(f'/api/tasks/{task_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Test Task')
    
    def test_get_nonexistent_task(self):
        """Test retrieving a non-existent task"""
        response = self.client.get('/api/tasks/999')
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_update_task(self):
        """Test updating a task"""
        # Create a task
        create_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Original Title', 'status': 'pending'}),
            content_type='application/json')
        task_id = json.loads(create_response.data)['id']
        
        # Update the task
        response = self.client.put(f'/api/tasks/{task_id}',
            data=json.dumps({'title': 'Updated Title', 'status': 'completed'}),
            content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Updated Title')
        self.assertEqual(data['status'], 'completed')
    
    def test_update_nonexistent_task(self):
        """Test updating a non-existent task"""
        response = self.client.put('/api/tasks/999',
            data=json.dumps({'title': 'New Title'}),
            content_type='application/json')
        
        self.assertEqual(response.status_code, 404)
    
    def test_delete_task(self):
        """Test deleting a task"""
        # Create a task
        create_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'To Delete'}),
            content_type='application/json')
        task_id = json.loads(create_response.data)['id']
        
        # Delete the task
        response = self.client.delete(f'/api/tasks/{task_id}')
        self.assertEqual(response.status_code, 200)
        
        # Verify it's deleted
        get_response = self.client.get(f'/api/tasks/{task_id}')
        self.assertEqual(get_response.status_code, 404)
    
    def test_delete_nonexistent_task(self):
        """Test deleting a non-existent task"""
        response = self.client.delete('/api/tasks/999')
        self.assertEqual(response.status_code, 404)
    
    # ========================================================================
    # Comment CRUD Tests
    # ========================================================================
    
    def test_create_comment(self):
        """Test creating a comment for a task"""
        # Create a task first
        task_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Test Task'}),
            content_type='application/json')
        task_id = json.loads(task_response.data)['id']
        
        # Create a comment
        response = self.client.post(f'/api/tasks/{task_id}/comments',
            data=json.dumps({'content': 'Great task!'}),
            content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['content'], 'Great task!')
        self.assertEqual(data['task_id'], task_id)
    
    def test_create_comment_missing_content(self):
        """Test creating a comment without content"""
        # Create a task first
        task_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Test Task'}),
            content_type='application/json')
        task_id = json.loads(task_response.data)['id']
        
        response = self.client.post(f'/api/tasks/{task_id}/comments',
            data=json.dumps({}),
            content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
    
    def test_create_comment_nonexistent_task(self):
        """Test creating a comment for a non-existent task"""
        response = self.client.post('/api/tasks/999/comments',
            data=json.dumps({'content': 'Comment'}),
            content_type='application/json')
        
        self.assertEqual(response.status_code, 404)
    
    def test_get_all_comments(self):
        """Test retrieving all comments for a task"""
        # Create a task
        task_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Test Task'}),
            content_type='application/json')
        task_id = json.loads(task_response.data)['id']
        
        # Create comments
        self.client.post(f'/api/tasks/{task_id}/comments',
            data=json.dumps({'content': 'Comment 1'}),
            content_type='application/json')
        self.client.post(f'/api/tasks/{task_id}/comments',
            data=json.dumps({'content': 'Comment 2'}),
            content_type='application/json')
        
        response = self.client.get(f'/api/tasks/{task_id}/comments')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data), 2)
    
    def test_get_comments_nonexistent_task(self):
        """Test retrieving comments for a non-existent task"""
        response = self.client.get('/api/tasks/999/comments')
        self.assertEqual(response.status_code, 404)
    
    def test_get_single_comment(self):
        """Test retrieving a single comment"""
        # Create a task
        task_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Test Task'}),
            content_type='application/json')
        task_id = json.loads(task_response.data)['id']
        
        # Create a comment
        comment_response = self.client.post(f'/api/tasks/{task_id}/comments',
            data=json.dumps({'content': 'Test Comment'}),
            content_type='application/json')
        comment_id = json.loads(comment_response.data)['id']
        
        response = self.client.get(f'/api/tasks/{task_id}/comments/{comment_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['content'], 'Test Comment')
    
    def test_get_nonexistent_comment(self):
        """Test retrieving a non-existent comment"""
        # Create a task
        task_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Test Task'}),
            content_type='application/json')
        task_id = json.loads(task_response.data)['id']
        
        response = self.client.get(f'/api/tasks/{task_id}/comments/999')
        self.assertEqual(response.status_code, 404)
    
    def test_update_comment(self):
        """Test updating a comment"""
        # Create a task
        task_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Test Task'}),
            content_type='application/json')
        task_id = json.loads(task_response.data)['id']
        
        # Create a comment
        comment_response = self.client.post(f'/api/tasks/{task_id}/comments',
            data=json.dumps({'content': 'Original Comment'}),
            content_type='application/json')
        comment_id = json.loads(comment_response.data)['id']
        
        # Update the comment
        response = self.client.put(f'/api/tasks/{task_id}/comments/{comment_id}',
            data=json.dumps({'content': 'Updated Comment'}),
            content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['content'], 'Updated Comment')
    
    def test_update_nonexistent_comment(self):
        """Test updating a non-existent comment"""
        # Create a task
        task_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Test Task'}),
            content_type='application/json')
        task_id = json.loads(task_response.data)['id']
        
        response = self.client.put(f'/api/tasks/{task_id}/comments/999',
            data=json.dumps({'content': 'New Content'}),
            content_type='application/json')
        
        self.assertEqual(response.status_code, 404)
    
    def test_delete_comment(self):
        """Test deleting a comment"""
        # Create a task
        task_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Test Task'}),
            content_type='application/json')
        task_id = json.loads(task_response.data)['id']
        
        # Create a comment
        comment_response = self.client.post(f'/api/tasks/{task_id}/comments',
            data=json.dumps({'content': 'To Delete'}),
            content_type='application/json')
        comment_id = json.loads(comment_response.data)['id']
        
        # Delete the comment
        response = self.client.delete(f'/api/tasks/{task_id}/comments/{comment_id}')
        self.assertEqual(response.status_code, 200)
        
        # Verify it's deleted
        get_response = self.client.get(f'/api/tasks/{task_id}/comments/{comment_id}')
        self.assertEqual(get_response.status_code, 404)
    
    def test_delete_nonexistent_comment(self):
        """Test deleting a non-existent comment"""
        # Create a task
        task_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Test Task'}),
            content_type='application/json')
        task_id = json.loads(task_response.data)['id']
        
        response = self.client.delete(f'/api/tasks/{task_id}/comments/999')
        self.assertEqual(response.status_code, 404)
    
    def test_cascade_delete_comments_with_task(self):
        """Test that comments are deleted when a task is deleted"""
        # Create a task
        task_response = self.client.post('/api/tasks',
            data=json.dumps({'title': 'Test Task'}),
            content_type='application/json')
        task_id = json.loads(task_response.data)['id']
        
        # Create a comment
        self.client.post(f'/api/tasks/{task_id}/comments',
            data=json.dumps({'content': 'Test Comment'}),
            content_type='application/json')
        
        # Delete the task
        self.client.delete(f'/api/tasks/{task_id}')
        
        # Verify comments are deleted
        response = self.client.get(f'/api/tasks/{task_id}/comments')
        self.assertEqual(response.status_code, 404)


if __name__ == '__main__':
    unittest.main()
