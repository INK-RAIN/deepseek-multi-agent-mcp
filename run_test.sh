#!/bin/bash

# Ensure the script stops on error
set -e

echo "Starting Multi-Agent System Test..."
echo "Query: 帮我写一篇关于AI Agent的文章"

python3 main.py --query "帮我写一篇关于AI Agent的文章"

echo "Test Completed Successfully."
