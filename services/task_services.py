from config.database import db
from models.task_model import Task

def create_task_service(data, user_id):

    title = data.get("title")

    new_task = Task(
        title=title,
        user_id=user_id
    )

    db.session.add(new_task)
    db.session.commit()

    return {
        "message": "Task created successfully"
    }, 201


def get_tasks_service(user_id):

    tasks = Task.query.filter_by(
        user_id=user_id
    ).all()

    result = []

    for task in tasks:
        result.append({
            "id": task.id,
            "title": task.title,
            "completed": task.completed
        })

    return result, 200
def update_task_service(task_id, data, user_id):

    task = Task.query.filter_by(
        id=task_id,
        user_id=user_id
    ).first()

    if not task:
        return {"message": "Task not found"}, 404

    task.title = data.get("title")
    task.completed = data.get("completed")

    db.session.commit()

    return {
        "message": "Task updated successfully"
    }, 200
def patch_task_service(task_id, data, user_id):

    task = Task.query.filter_by(
        id=task_id,
        user_id=user_id
    ).first()

    if not task:
        return {"message": "Task not found"}, 404

    if "title" in data:
        task.title = data["title"]

    if "completed" in data:
        task.completed = data["completed"]

    db.session.commit()

    return {
        "message": "Task patched successfully"
    }, 200
def delete_task_service(task_id, user_id):

    task = Task.query.filter_by(
        id=task_id,
        user_id=user_id
    ).first()

    if not task:
        return {
            "message": "Task not found"
        }, 404

    db.session.delete(task)
    db.session.commit()

    return {
        "message": "Task deleted successfully"
    }, 200