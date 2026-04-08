from env.environment import CustomerSupportEnv
from env.models import Action

env = CustomerSupportEnv()

obs = env.reset()
print("Message:", obs.message)

# Dummy action
action = Action(category="Billing", priority="Medium")

obs, reward, done, _ = env.step(action)

print("Reward:", reward)