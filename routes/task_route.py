from flask import Blueprint, request, jsonify
from middleware.jwt_middleware import token_required

from services.task_services import (
    create_task_service,
    get_tasks_service,
    update_task_service,
    patch_task_service,
    delete_task_service
)

task_bp = Blueprint('tasks', __name__)


# CREATE TASK
@task_bp.route('/', methods=['POST'])
@token_required
def create_task():

    data = request.get_json()

    response, status = create_task_service(
        data,
        request.user_id
    )

    return jsonify(response), status


# GET TASKS
@task_bp.route('/', methods=['GET'])
@token_required
def get_tasks():

    response, status = get_tasks_service(
        request.user_id
    )

    return jsonify(response), status


# UPDATE TASK
@task_bp.route('/<int:task_id>', methods=['PUT'])
@token_required
def update_task(task_id):

    data = request.get_json()

    response, status = update_task_service(
        task_id,
        data,
        request.user_id
    )

    return jsonify(response), status


# PATCH TASK
@task_bp.route('/<int:task_id>', methods=['PATCH'])
@token_required
def patch_task(task_id):

    data = request.get_json()

    response, status = patch_task_service(
        task_id,
        data,
        request.user_id
    )

    return jsonify(response), status
@task_bp.route('/logout', methods=['POST'])
@token_required
def logout():

    return jsonify({
        "message": "Logout successful"
    }), 200

@task_bp.route('/<int:task_id>', methods=['DELETE'])
@token_required
def delete_task(task_id):

    response, status = delete_task_service(
        task_id,
        request.user_id
    )

    return jsonify(response), status