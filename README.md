use "git clone --recurse-submodules"

<!-- create venv -->
uv venv

<!-- install the required dependencies -->
uv pip install -e .
uv pip install -e ./dependencies

<!-- check -->
make sure metadrive-simulator is in the "uv pip list" command