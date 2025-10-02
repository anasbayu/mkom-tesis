import metadrive
from metadrive import MetaDriveEnv

def test_metadrive():
    print("This is test_metadrive.py")
    env = MetaDriveEnv(dict(use_render=True))
    obs = env.reset()
    for _ in range(1000):
        action = env.action_space.sample()
        obs, reward, done, info = env.step(action)
        env.render()
        if done:
            obs = env.reset()
    env.close()