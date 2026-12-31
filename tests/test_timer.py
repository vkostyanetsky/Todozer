from todozer.todo.task_todo import TaskTodo


def test_timer_crosses_midnight():
    task = TaskTodo("- Working late")
    task.lines.append("22:00 - 00:09")
    assert task.timer == {"hour": 2, "minute": 9}
    assert task.timer_string == "2h 9m"


def test_timer_combines_same_day_and_overnight_entries():
    task = TaskTodo("- Multiple intervals")
    task.lines.extend(["9:10 - 10:10", "23:59 - 00:00", "08:00 - 08:00"])
    assert task.timer == {"hour": 1, "minute": 1}


def test_timer_ignores_incomplete_and_invalid_entries():
    task = TaskTodo("- Unfinished")
    task.lines.extend(["22:00 - ", "22:00 - 25:00", "note without times"])
    assert task.timer == {"hour": 0, "minute": 0}
