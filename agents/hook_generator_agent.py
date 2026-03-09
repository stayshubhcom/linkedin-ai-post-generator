from agents.base_agent import BaseAgent
from services.hook_generator import HookGenerator


class HookGeneratorAgent(BaseAgent):

    def run(self, state):

        print("Running Hook Generator")

        topic = state.topic
        strategy = state.strategy

        generator = HookGenerator()

        hooks = generator.generate(topic, strategy)

        state.hooks = hooks

        print("Generated Hooks:")
        for h in hooks:
            print("-", h)

        return state