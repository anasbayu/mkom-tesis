import gymnasium
import highway_env
import numpy as np
import keyboard
import sys
import os
import matplotlib.pyplot as plt


def get_key():
    # this function will return an action based on key presses
    # following the action space of highway-env in DiscreteMetaAction 
    # (0: Right, 1: Idle, 2: Left, 3: Faster, 4: Slower)

    if keyboard.is_pressed('down'):
        return 2  # Change lane left
    elif keyboard.is_pressed('up'):
        return 0  # Change lane right
    elif keyboard.is_pressed('left'):
        return 4  # Slower
    elif keyboard.is_pressed('right'):
        return 3  # Faster
    elif keyboard.is_pressed('q') or keyboard.is_pressed('esc'):
        return 'quit'
    else:
        return 1  # Idle

def draw_occupancy_grid(obs, reward):
    plt.imshow(obs.T, cmap='Greys')
    plt.title(f"Reward: {reward:.2f}")
    plt.draw()
    plt.pause(0.01) # Small pause to allow plot to update
    plt.clf()

def convert_expert_data(observation, action, reward):
    # Convert the lists to NumPy arrays
    expert_observations = np.array(observation)
    expert_actions = np.array(action)
    expert_rewards = np.array(reward)

    # Save the data in the .npz format that imitation expects
    file_path = "file/expert_data/expert_data.npz"


    np.savez_compressed(
        file_path,
        observations=expert_observations,
        actions=expert_actions,
        rewards=expert_rewards
    )
    
    print(f"Expert data saved to {file_path}")


def main():
    config = {
        "vehicles_count": 30,  # number of other vehicles
        "lanes_count": 4,      # number of lanes
        "duration": 100,       # episode duration
        "grid_size": [[-25, 25], [-25, 25]], # [[x_min, x_max], [y_min, y_max]], boundaries for the occupancy grid
        "grid_step": [5, 5],    # [x_step, y_step], step size for each occupancy grid
    }

    env = gymnasium.make('highway-v0', config=config, render_mode='human')
    obs, info = env.reset()
    done = False

    # Initialize lists to store the expert data
    expert_observations = []
    expert_actions = []
    expert_rewards = []

    # Create a figure for displaying the observation grid
    plt.ion()  # Turn on interactive mode
    fig, ax = plt.subplots(1, 1)

    print("Manual control enabled")
    print("(0: Right, 1: Idle, 2: Left, 3: Faster, 4: Slower)")

    while not done:
        env.render()
        action = get_key()

        if action == 'quit':
            break

        try:
            action = int(action)
            if action < 0 or action >= env.action_space.n:
                print("Invalid action, using 1.")
                action = 1 # Idle
        except ValueError:
            print("Invalid input, using 1.")
            action = 1 # Idle

        obs, reward, terminated, truncated, info = env.step(action)
        done = terminated or truncated

        # Append the data to the lists
        expert_observations.append(obs)
        expert_actions.append(action)
        expert_rewards.append(reward)

        # Visualize the occupancy grid observation
        draw_occupancy_grid(obs, reward)


    # Convert the lists to NumPy arrays
    convert_expert_data(expert_observations, expert_actions, expert_rewards)

    env.close()
    sys.exit()