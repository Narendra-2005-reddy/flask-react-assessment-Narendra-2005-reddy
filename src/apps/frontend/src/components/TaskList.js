import React, { useState } from 'react';
import CommentSection from './CommentSection';
import './TaskList.css';

function TaskList({ tasks, onDeleteTask, onUpdateTask, fetchTasks }) {
  const [expandedTaskId, setExpandedTaskId] = useState(null);
  const [editingTaskId, setEditingTaskId] = useState(null);
  const [editData, setEditData] = useState({});

  const toggleExpand = (taskId) => {
    setExpandedTaskId(expandedTaskId === taskId ? null : taskId);
  };

  const handleEditClick = (task) => {
    setEditingTaskId(task.id);
    setEditData({
      title: task.title,
      description: task.description,
      status: task.status
    });
  };

  const handleEditChange = (field, value) => {
    setEditData({
      ...editData,
      [field]: value
    });
  };

  const handleSaveEdit = async (taskId) => {
    await onUpdateTask(taskId, editData);
    setEditingTaskId(null);
    setEditData({});
  };

  const handleCancelEdit = () => {
    setEditingTaskId(null);
    setEditData({});
  };

  const getStatusBadgeClass = (status) => {
    switch (status) {
      case 'completed':
        return 'badge badge-completed';
      case 'in-progress':
        return 'badge badge-in-progress';
      case 'pending':
      default:
        return 'badge badge-pending';
    }
  };

  return (
    <div className="task-list">
      {tasks.map((task) => (
        <div key={task.id} className="task-card">
          <div className="task-header">
            <div className="task-title-section">
              <button
                className="expand-btn"
                onClick={() => toggleExpand(task.id)}
              >
                {expandedTaskId === task.id ? '▼' : '▶'}
              </button>
              {editingTaskId === task.id ? (
                <input
                  type="text"
                  value={editData.title}
                  onChange={(e) => handleEditChange('title', e.target.value)}
                  className="edit-title-input"
                />
              ) : (
                <h3 className="task-title">{task.title}</h3>
              )}
              <span className={getStatusBadgeClass(task.status)}>
                {task.status}
              </span>
            </div>

            <div className="task-actions">
              {editingTaskId === task.id ? (
                <>
                  <button
                    className="btn btn-success"
                    onClick={() => handleSaveEdit(task.id)}
                  >
                    Save
                  </button>
                  <button
                    className="btn btn-secondary"
                    onClick={handleCancelEdit}
                  >
                    Cancel
                  </button>
                </>
              ) : (
                <>
                  <button
                    className="btn btn-secondary"
                    onClick={() => handleEditClick(task)}
                  >
                    Edit
                  </button>
                  <button
                    className="btn btn-danger"
                    onClick={() => {
                      if (window.confirm('Are you sure?')) {
                        onDeleteTask(task.id);
                      }
                    }}
                  >
                    Delete
                  </button>
                </>
              )}
            </div>
          </div>

          {expandedTaskId === task.id && (
            <div className="task-content">
              {editingTaskId === task.id ? (
                <>
                  <div className="edit-field">
                    <label>Description</label>
                    <textarea
                      value={editData.description}
                      onChange={(e) => handleEditChange('description', e.target.value)}
                      className="edit-description-input"
                      rows="3"
                    />
                  </div>
                  <div className="edit-field">
                    <label>Status</label>
                    <select
                      value={editData.status}
                      onChange={(e) => handleEditChange('status', e.target.value)}
                      className="edit-status-input"
                    >
                      <option value="pending">Pending</option>
                      <option value="in-progress">In Progress</option>
                      <option value="completed">Completed</option>
                    </select>
                  </div>
                </>
              ) : (
                <>
                  <p className="task-description">{task.description || 'No description'}</p>
                  <p className="task-meta">
                    Created: {new Date(task.created_at).toLocaleDateString()}
                  </p>
                </>
              )}

              <CommentSection taskId={task.id} fetchTasks={fetchTasks} />
            </div>
          )}
        </div>
      ))}
    </div>
  );
}

export default TaskList;
