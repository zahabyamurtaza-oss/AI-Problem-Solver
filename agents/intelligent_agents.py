from collections import deque
import random

# Grid environment
class GridWorld:

    def __init__(self):

        self.rows = 5
        self.cols = 5

        self.start = (0, 0)
        self.goal = (4, 4)

        self.obstacles = {
            (0, 1),
            (1, 1),
            (3, 2),
            (3, 4)
        }

        self.actions = {
            "Right": (0, 1),
            "Down": (1, 0),
            "Left": (0, -1),
            "Up": (-1, 0)
        }

    def get_valid_actions(self, position):

        valid = []

        for action, (dr, dc) in self.actions.items():

            new_position = (
                position[0] + dr,
                position[1] + dc
            )

            if (
                0 <= new_position[0] < self.rows
                and 0 <= new_position[1] < self.cols
                and new_position not in self.obstacles
            ):
                valid.append(action)

        return valid

    def move(self, position, action):

        dr, dc = self.actions[action]

        return (
            position[0] + dr,
            position[1] + dc
        )


# 1. Simple Reflex Agent
class SimpleReflexAgent:

    def run(self, environment):

        position = environment.start
        path = [position]

        max_steps = 30

        for _ in range(max_steps):

            if position == environment.goal:
                break

            valid_actions = environment.get_valid_actions(position)

            if not valid_actions:
                break

            # Fixed condition-action rules
            if "Right" in valid_actions:
                action = "Right"

            elif "Down" in valid_actions:
                action = "Down"

            elif "Left" in valid_actions:
                action = "Left"

            else:
                action = "Up"

            position = environment.move(position, action)
            path.append(position)

        return path


# 2. Goal-Based Agent
class GoalBasedAgent:
    """Plans a route to the goal (breadth-first) before acting."""

    def run(self, environment):
        queue = deque([[environment.start]])
        seen = {environment.start}
        while queue:
            path = queue.popleft()
            if path[-1] == environment.goal:
                return path
            for action in environment.get_valid_actions(path[-1]):
                nxt = environment.move(path[-1], action)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(path + [nxt])
        return [environment.start]


# 3. Learning Agent using Q-Learning
class LearningAgent:

    def __init__(self):

        self.q_table = {}

        self.alpha = 0.2
        self.gamma = 0.9
        self.epsilon = 0.3

        self.random = random.Random(42)

    def get_q(self, state, action):

        return self.q_table.get((state, action), 0.0)

    def train(self, environment, episodes=2000):

        rewards = []

        for episode in range(episodes):

            position = environment.start
            total_reward = 0

            for _ in range(50):

                valid_actions = environment.get_valid_actions(position)

                if not valid_actions:
                    break

                # Exploration or exploitation
                if self.random.random() < self.epsilon:

                    action = self.random.choice(valid_actions)

                else:

                    action = max(
                        valid_actions,
                        key=lambda a: self.get_q(position, a)
                    )

                next_position = environment.move(position, action)

                if next_position == environment.goal:
                    reward = 100

                else:
                    reward = -1

                old_q = self.get_q(position, action)

                next_actions = environment.get_valid_actions(next_position)

                if next_position == environment.goal or not next_actions:
                    future_q = 0

                else:
                    future_q = max(
                        self.get_q(next_position, a)
                        for a in next_actions
                    )

                new_q = old_q + self.alpha * (
                    reward + self.gamma * future_q - old_q
                )

                self.q_table[(position, action)] = new_q

                total_reward += reward

                position = next_position

                if position == environment.goal:
                    break

            rewards.append(total_reward)

            # Gradually reduce exploration
            self.epsilon = max(0.02, self.epsilon * 0.995)

        return rewards

    def run(self, environment):

        position = environment.start
        path = [position]

        max_steps = 30

        for _ in range(max_steps):

            if position == environment.goal:
                break

            valid_actions = environment.get_valid_actions(position)

            if not valid_actions:
                break

            action = max(
                valid_actions,
                key=lambda a: self.get_q(position, a)
            )

            position = environment.move(position, action)

            path.append(position)

        return path


# Rational agent performance evaluation
def evaluate_agent(environment, path):

    reached_goal = path[-1] == environment.goal

    return {
        "Goal Reached": reached_goal,
        "Steps Taken": len(path) - 1,
        "Solution Quality": "Successful" if reached_goal else "Unsuccessful",
        "Efficiency": (
            "Efficient" if reached_goal and len(path) <= 9
            else "Needs Improvement"
        )
    }
