import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';
import TaskList from './components/TaskList';
import TaskForm from './components/TaskForm';

const API_URL = 'http://localhost:5000/api';

function App() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Fetch all tasks
  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await axios.get(`${API_URL}/tasks`);
      setTasks(response.data);
    } catch (err) {
      setError('Failed to fetch tasks');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleAddTask = async (taskData) => {
    try {
      const response = await axios.post(`${API_URL}/tasks`, taskData);
      setTasks([...tasks, response.data]);
    } catch (err) {
      setError('Failed to add task');
      console.error(err);
    }
  };

  const handleDeleteTask = async (taskId) => {
    try {
      await axios.delete(`${API_URL}/tasks/${taskId}`);
      setTasks(tasks.filter(task => task.id !== taskId));
    } catch (err) {
      setError('Failed to delete task');
      console.error(err);
    }
  };

  const handleUpdateTask = async (taskId, updatedData) => {
    try {
      const response = await axios.put(`${API_URL}/tasks/${taskId}`, updatedData);
      setTasks(tasks.map(task => task.id === taskId ? response.data : task));
    } catch (err) {
      setError('Failed to update task');
      console.error(err);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Task & Comment Manager</h1>
      </header>

      <main className="App-main">
        {error && <div className="error-message">{error}</div>}

        <section className="add-task-section">
          <h2>Add New Task</h2>
          <TaskForm onAddTask={handleAddTask} />
        </section>

        <section className="tasks-section">
          <h2>Tasks</h2>
          {loading ? (
            <p>Loading tasks...</p>
          ) : tasks.length === 0 ? (
            <p>No tasks yet. Create one to get started!</p>
          ) : (
            <TaskList
              tasks={tasks}
              onDeleteTask={handleDeleteTask}
              onUpdateTask={handleUpdateTask}
              fetchTasks={fetchTasks}
            />
          )}
        </section>
      </main>
    </div>
  );
}

export default App;
