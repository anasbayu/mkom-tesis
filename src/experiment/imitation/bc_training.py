import gymnasium as gym
import numpy as np

import os
from imitation.data.types import Trajectory, DictObs
import imitation.data.serialize as data_serialize

from stable_baselines3 import PPO
from stable_baselines3.common.evaluation import evaluate_policy
from stable_baselines3.common.vec_env import DummyVecEnv

from imitation.data import rollout
from imitation.data.wrappers import RolloutInfoWrapper
from imitation.algorithms.bc import BC
from imitation.util.util import make_vec_env


# Step 1: Load Expert Data from file
expert_data_path = os.path.join("file", "expert_data", "expert_data.npz")
print(f"Loading expert demonstrations from {expert_data_path}...")
expert_trajectories = data_serialize.load(expert_data_path)

# Make a vectorized environment
venv = make_vec_env("highway-v0", n_envs=2)

# Step 2: Set up and Train the Behavioral Cloning (BC) Algorithm

# Create the BC algorithm instance.
# The policy will be trained to mimic the expert's actions.
bc_trainer = BC(
    observation_space=venv.observation_space,
    action_space=venv.action_space,
    expert_data=expert_trajectories,
)

print("Training the BC policy...")
bc_trainer.train(n_epochs=50)

# Step 3: Evaluate the Trained Policy

print("Evaluating the trained BC policy...")
# We use evaluate_policy to see how well the new policy performs
mean_reward, std_reward = evaluate_policy(
    bc_trainer.policy,
    venv,
    n_eval_episodes=10,
    deterministic=True,
    render=False,
)

print(f"Mean reward of the BC policy: {mean_reward} +/- {std_reward}")

# Save the trained policy for later use
bc_trainer.save("bc_highway_model")

print("BC model saved as bc_highway_model.zip")