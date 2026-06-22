#!/bin/bash

# TendSign Advertisement Extractor - Setup Script (Enhanced)
# Enhanced version with recursive selector support

echo "=== TendSign Advertisement Extractor Setup (Enhanced) ==="
echo "🚀 Setting up enhanced recursive selector version..."
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python --version 2>&1)
if [[ $? -eq 0 ]]; then
    echo "✓ Found: $python_version"
else
    echo "✗ Python not found. Please install Python 3.7 or higher."
    exit 1
fi

# Install Python packages
echo ""
echo "📦 Installing Python packages..."
if pip install -r requirements.txt; then
    echo "✓ Python packages installed successfully"
else
    echo "✗ Failed to install Python packages"
    exit 1
fi

# Install Playwright browsers
echo ""
echo "🎭 Installing Playwright browser binaries..."
if python -m playwright install; then
    echo "✓ Playwright browsers installed successfully"
else
    echo "✗ Failed to install Playwright browsers"
    echo "Note: You can still use the Selenium version"
fi

# Install Microsoft Edge specifically for Playwright
echo ""
echo "Installing Microsoft Edge for Playwright..."
if python -m playwright install msedge; then
    echo "✓ Microsoft Edge installed successfully"
else
    echo "✗ Failed to install Microsoft Edge"
    echo "Note: Chromium will be used as fallback"
fi

echo ""
echo "=== Setup Complete ==="
echo "🎉 Enhanced recursive selector system ready!"
echo ""
echo "Available scripts:"
echo ""
echo "Enhanced versions (RECOMMENDED):"
echo "  🔄 extract-tbody-enhanced.py (Selenium + recursive selectors)"
echo "  🔄 extract-tbody-playwright-enhanced.py (Playwright + recursive selectors)"
echo "  🧪 test_recursive_selectors.py (Test suite)"
echo ""
echo "Original versions (maintained):"
echo "  📄 extract-tbody.py (Original Selenium)"
echo "  📄 extract-tbody-playwright.py (Original Playwright)"
echo ""
echo "To run: python extract-tbody-enhanced.py"
echo ""
echo "Features of enhanced version:"
echo "  ✅ XPath → JavaScript → CSS recursive selector fallback"
echo "  ✅ Multiple table structure detection"
echo "  ✅ Advanced debugging and logging"
echo "  ✅ Cross-browser compatibility"
echo "  ✅ Robust error handling"
echo ""
echo "For more information, see README-enhanced.md"
