#!/bin/bash
# System update
pkg update -y
pkg upgrade -y

# Install dependencies
pkg install python -y
pkg install mpv -y

# Install Python packages
pip install -r requirements.txt

echo "Setup complete! Run 'python jarvis.py' to start Jarvis."
