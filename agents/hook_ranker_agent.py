from agents.base_agent import BaseAgent
from services.hook_ranker import HookRanker


class HookRankerAgent(BaseAgent):

    def run(self, state):

        print("Running Hook Ranker")

        topic = state.topic
        hooks = state.hooks

        ranker = HookRanker()

        result = ranker.select_best(topic, hooks)

        print(result)

        try:
            number = int(result.split("best_hook_number:")[1].split("\n")[0].strip())
            best_hook = hooks[number - 1]
        except:
            best_hook = hooks[0]

        state.best_hook = best_hook

        print("Selected Hook:", best_hook)

        return state