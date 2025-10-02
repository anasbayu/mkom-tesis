import numpy as np

def read_npz_data(file_path):
    """
    Loads a .npz file and prints its contents to the terminal.
    """
    try:
        # Load the .npz file
        loaded_data = np.load(file_path, allow_pickle=True)
        
        print(f"Successfully loaded data from: {file_path}")
        print("---------------------------------------")
        
        # Iterate through all the arrays stored in the .npz file
        for key in loaded_data.files:
            array = loaded_data[key]
            print(f"Key: '{key}'")
            print(f"  Shape: {array.shape}")
            print(f"  Data type: {array.dtype}")
            
            # Print a small sample of the data to see what it looks like
            print(f"  Sample data (first 5 elements):\n{array[:5]}\n")
            
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    file_name = "file/expert_data/expert_data.npz"
    read_npz_data(file_name)