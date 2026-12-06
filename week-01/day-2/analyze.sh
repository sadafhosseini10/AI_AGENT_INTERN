#!/bin/bash

# log Analysis script

LOG_FILE="system.log"
OUTPUT_FILE="problems.txt"

# check if log file exists
if [[ ! -f "$LOG_FILE" ]]; then
    echo "Log file not found!"
    exit 1
fi

# count all ERROR lines
ERROR_COUNT=$(grep -c "ERROR" "$LOG_FILE")

# save all non-INFO lines 
grep -v "^INFO" "$LOG_FILE" > "$OUTPUT_FILE"

# find the most frequent user
TOP_USER=$(grep -oE 'user=[^ ]+' "$LOG_FILE" | cut -d= -f2 | sort | uniq -c | sort -nr | head -n 1 | awk '{print $2}')

#Display results
echo "Total Errors: $ERROR_COUNT"
echo "problems saved in $OUTPUT_FILE"
echo "most frequent user : $TOP_USER"
