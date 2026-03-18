from typing import Dict, List

from app.models import Task, db


def list_tasks() -> List[Dict[str, object]]:
    """Retorna todas as tarefas ordernadas por data de criação (mais recentes primeiro)."""
    tasks = db.session.query(Task).order_by(Task.created_at.desc()).all()
    return [task.to_dict() for task in tasks]


def add_task(title: str, description: str = "") -> Dict[str, object]:
    """Cria e salva uma nova tarefa no banco de dados."""
    clean_title = title.strip()
    clean_description = description.strip()

    if len(clean_title) < 3:
        raise ValueError("O titulo deve conter pelo menos 3 caracteres.")

    task = Task(title=clean_title, description=clean_description)
    db.session.add(task)
    db.session.commit()

    return task.to_dict()


def toggle_task_status(task_id: int) -> Dict[str, object]:
    """Alterna o status de uma tarefa (feita/não feita)."""
    task = _find_task(task_id)
    task.done = not task.done
    db.session.commit()
    return task.to_dict()


def delete_task(task_id: int) -> None:
    """Deleta uma tarefa do banco de dados."""
    task = _find_task(task_id)
    db.session.delete(task)
    db.session.commit()


def _find_task(task_id: int) -> Task:
    """Encontra uma tarefa por ID, lança ValueError se não encontrada."""
    task = db.session.query(Task).filter_by(id=task_id).first()
    if task is None:
        raise ValueError("Tarefa nao encontrada.")
    return task