def grade(task, action):
    score = 0.0

    if action.category == task["category"]:
        score += 0.5

    if action.priority == task["priority"]:
        score += 0.5

    return score