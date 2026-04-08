from env.models import Observation, Action

class CustomerSupportEnv:

    def __init__(self):
        self.tasks = [
            {
                "message": "My payment failed",
                "category": "Billing",
                "priority": "Medium"
            },
            {
                "message": "App is crashing",
                "category": "Technical",
                "priority": "High"
            },
            {
                "message": "How to reset password?",
                "category": "General",
                "priority": "Low"
            }
        ]
        self.index = 0
        self.done = False

    def reset(self):
        self.index = 0
        self.done = False
        task = self.tasks[self.index]
        return Observation(message=task["message"])

    def step(self, action: Action):
        task = self.tasks[self.index]
        reward = 0.0

        if action.category == task["category"]:
            reward += 0.5
        else:
            reward -= 0.1

        if action.priority == task["priority"]:
            reward += 0.5
        else:
            reward -= 0.1

        self.index += 1
        if self.index >= len(self.tasks):
            self.done = True

        return Observation(message=task["message"]), reward, self.done, {}

    def state(self):
        return self.tasks[self.index]