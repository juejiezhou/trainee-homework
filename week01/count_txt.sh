#!/bin/bash

# Check if a directory argument is provided
if [ -z "$1" ]; then
    echo "Usage: $0 <directory_path>"
    exit 1
fi

# Check if the provided argument is actually a directory
if [ ! -d "$1" ]; then
    echo "Error: '$1' is not a valid directory."
    exit 1
fi

# Find all .txt files in the specified directory and count them
file_count=$(find "$1" -type f -name "*.txt" | wc -l)

# Output the result
echo "Number of .txt files in '$1': $file_count"
