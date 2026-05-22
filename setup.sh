print("""#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

# Define the name of the virtual environment directory
VENV_DIR="venv"

echo "Creating a Python virtual environment named '$VENV_DIR'..."
python3 -m venv "$VENV_DIR"

echo "Activating the virtual environment..."
# Check OS to use appropriate activation command
if [[ "$OSTYPE" == "linux-gnu" || "$OSTYPE" == "darwin" ]]; then
    # Linux or macOS
    source "$VENV_DIR"/bin/activate
else
    # Windows (PowerShell/CMD - note: this script is for bash, so providing as comment)
    echo "For Windows, use '.\\$VENV_DIR\\Scripts\\activate' in PowerShell or 'call $VENV_DIR\\Scripts\\activate.bat' in CMD to activate."
    echo "Proceeding with installation, but activation might be manual if not in a bash-compatible environment."
    # Attempt to activate for bash on Windows (e.g., Git Bash)
    source "$VENV_DIR"/Scripts/activate || true # '|| true' to prevent script from exiting if activation fails
fi

echo "Upgrading pip..."
pip install --upgrade pip

echo "Installing packages from requirements.txt..."
pip install -r requirements.txt

echo "Setup complete!"
echo "\nTo run the Streamlit application, make sure your virtual environment is activated (if it wasn't automatically for your shell), and then run:"
echo "streamlit run app.py"
""")