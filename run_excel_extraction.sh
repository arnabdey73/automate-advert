#!/bin/bash
# Excel Data Extraction Runner
# This script ensures the correct Python environment is used

echo "🚀 Excel Data Extraction Tool"
echo "=============================="

# Check if virtual environment exists
if [ -d ".venv" ]; then
    echo "📦 Activating virtual environment..."
    source .venv/Scripts/activate 2>/dev/null || source .venv/bin/activate
else
    echo "⚠️  No virtual environment found, using system Python"
fi

# Check if openpyxl is installed
python -c "import openpyxl" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "📥 Installing openpyxl..."
    pip install openpyxl
fi

# Run the extraction script with all arguments
echo "🔄 Running extraction script..."
python extract_csv.py "$@"

echo ""
echo "✅ Done!"
