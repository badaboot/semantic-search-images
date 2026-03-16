#!/bin/bash

if [ $# -ne 1 ]; then
    echo "Usage: $0 <path_to_image_directory>"
    exit 1
fi

IMAGE_DIR="$1"
OUTPUT_FILE="descriptions.json"

if [ ! -d "$IMAGE_DIR" ]; then
    echo "Error: '$IMAGE_DIR' is not a directory"
    exit 1
fi

echo "[" > "$OUTPUT_FILE"

first=true

find "$IMAGE_DIR" -maxdepth 1 -type f | grep -iE "\.(jpg|jpeg|png|gif|webp|bmp)$" | while read -r img; do
    echo "==> $img"
    description=$(python3 ollama-vision-cli.py "$img")
    echo "$description"

    # add comma between entries but not before the first
    if [ "$first" = true ]; then
        first=false
    else
        echo "," >> "$OUTPUT_FILE"
    fi

    # escape quotes in description for valid JSON
    escaped=$(echo "$description" | sed 's/"/\\"/g')

    echo "  {\"filepath\": \"$img\", \"description\": \"$escaped\"}" >> "$OUTPUT_FILE"
done

echo "]" >> "$OUTPUT_FILE"