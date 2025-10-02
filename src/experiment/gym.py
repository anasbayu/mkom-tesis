import gymnasium as gym


def main():
    env = gym.make("MountainCar-v0", render_mode="human")
    obs, info = env.reset()
    done = False

    while not done:
        action = env.action_space.sample()  # Sample a random action
        
        result = env.step(action)
        if len(result) == 4:
            # For older Gym versions returning 4 values
            obs, reward, done, info = result
            terminated = truncated = done
        else:
            # For Gymnasium returning 5 values
            obs, reward, terminated, truncated, info = result
            done = terminated or truncated

        print(f"Info: {info}")  # Print the info dictionary
        env.render()

    env.close()