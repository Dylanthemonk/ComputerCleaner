#!/bin/bash
# Setup script for Computer Cleaner

echo "Setting up Computer Cleaner..."

# Check if python3 is available
if ! command -v python3 &> /dev/null
then
    echo "python3 could not be found."
    # Try to install python3 based on the OS
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Check if it's Ubuntu/Debian
        if command -v apt-get &> /dev/null
        then
            echo "Installing Python 3..."
            sudo apt-get update
            sudo apt-get install python3 python3-pip
        # Check if it's Fedora/RHEL
        elif command -v dnf &> /dev/null
        then
            echo "Installing Python 3..."
            sudo dnf install python3 python3-pip
        # Check if it's CentOS/RHEL
        elif command -v yum &> /dev/null
        then
            echo "Installing Python 3..."
            sudo yum install python3 python3-pip
        else
            echo "Please install Python 3 and pip manually for your distribution"
            exit 1
        fi
    else
        echo "Please install Python 3 and pip manually for your OS"
        exit 1
    fi
fi

# Check if pip is available
if ! command -v pip3 &> /dev/null
then
    echo "pip3 could not be found."
    # Try to install pip based on the OS
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Check if it's Ubuntu/Debian
        if command -v apt-get &> /dev/null
        then
            echo "Installing pip..."
            sudo apt-get install python3-pip
        # Check if it's Fedora/RHEL
        elif command -v dnf &> /dev/null
        then
            echo "Installing pip..."
            sudo dnf install python3-pip
        # Check if it's CentOS/RHEL
        elif command -v yum &> /dev/null
        then
            echo "Installing pip..."
            sudo yum install python3-pip
        else
            echo "Please install pip manually for your distribution"
            exit 1
        fi
    else
        echo "Please install pip manually for your OS"
        exit 1
    fi
fi

# Install required packages
echo "Installing required packages..."
pip3 install -r requirements.txt

# Check if tkinter is available
if python3 -c "import tkinter" &> /dev/null
then
    echo "tkinter is available"
else
    echo "tkinter is not available. Installing..."
    # Try to install tkinter based on the OS
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Check if it's Ubuntu/Debian
        if command -v apt-get &> /dev/null
        then
            sudo apt-get update
            sudo apt-get install python3-tk
        # Check if it's Fedora/RHEL
        elif command -v dnf &> /dev/null
        then
            sudo dnf install python3-tkinter
        # Check if it's CentOS/RHEL
        elif command -v yum &> /dev/null
        then
            sudo yum install tkinter
        else
            echo "Please install tkinter manually for your distribution"
        fi
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        echo "On macOS, tkinter should be included with Python. If you're still having issues, try reinstalling Python from python.org"
    else
        echo "Please install tkinter manually for your OS"
    fi
fi

echo "Setup complete! You can now run the application with: python3 main.py"