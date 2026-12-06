#!/bin/bash
echo "=== System Health Report ==="
echo "User: $(whoami)"
echo "Date: $(date)"
echo "Current Directory: $(pwd)"
echo "Disk Usage:"
df -h | head -n 5
