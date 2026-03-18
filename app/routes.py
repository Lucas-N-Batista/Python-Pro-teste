import logging

from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.services.tasks import add_task, delete_task, list_tasks, toggle_task_status


logger = logging.getLogger(__name__)

main_blueprint = Blueprint("main", __name__)


@main_blueprint.get("/")
def index():
    tasks = list_tasks()
    return render_template("index.html", tasks=tasks)


@main_blueprint.post("/tasks")
def create_task():
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()

    if not title:
        flash("O titulo da tarefa e obrigatorio.", "error")
        return redirect(url_for("main.index"))

    try:
        add_task(title=title, description=description)
    except ValueError as error:
        logger.warning("Falha de validacao ao criar tarefa: %s", error)
        flash(str(error), "error")
    else:
        logger.info("Tarefa criada com sucesso: %s", title)
        flash("Tarefa criada com sucesso.", "success")

    return redirect(url_for("main.index"))


@main_blueprint.post("/tasks/<int:task_id>/toggle")
def complete_task(task_id: int):
    try:
        toggle_task_status(task_id)
    except ValueError as error:
        logger.warning("Falha ao alternar status da tarefa %s: %s", task_id, error)
        flash(str(error), "error")
    else:
        flash("Status da tarefa atualizado.", "success")

    return redirect(url_for("main.index"))


@main_blueprint.post("/tasks/<int:task_id>/delete")
def remove_task(task_id: int):
    try:
        delete_task(task_id)
    except ValueError as error:
        logger.warning("Falha ao remover tarefa %s: %s", task_id, error)
        flash(str(error), "error")
    else:
        flash("Tarefa removida com sucesso.", "success")

    return redirect(url_for("main.index"))