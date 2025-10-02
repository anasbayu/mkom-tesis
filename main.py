import src.experiment.test as test
import src.experiment.test_highway as test_highway
import src.experiment.pygame.test as test_pygame
import src.experiment.imitation.read_expert_data as read_expert_data
import src.experiment.gym as gym_example
import src.experiment.test_metadrive as test_metadrive

def main():
    # test.main()
    # test_highway.main()
    # test_pygame.main()
    test_metadrive.test_metadrive()
    # gym_example.main()
    # read_expert_data.read_npz_data("file/expert_data/expert_data.npz")


if __name__ == "__main__":
    main()
