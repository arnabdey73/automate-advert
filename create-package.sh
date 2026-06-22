#!/bin/bash

echo "Creating Power Automate package for import..."

# Create temporary directory structure
rm -rf package-temp
mkdir -p package-temp/Microsoft.Flow/flows
mkdir -p package-temp/Microsoft.Flow/connections

# Copy files to package structure
cp power-automate-advanced-authenticated-scraping.json package-temp/Microsoft.Flow/flows/
cp manifest.json package-temp/Microsoft.Flow/

# Create zip file using different methods
echo "Creating .zip package..."

# Method 1: Try zip command
if command -v zip &> /dev/null; then
    cd package-temp
    zip -r ../power-automate-package.zip *
    cd ..
    echo "✅ Package created using zip command"
# Method 2: Try 7z command (if available)
elif command -v 7z &> /dev/null; then
    cd package-temp
    7z a ../power-automate-package.zip *
    cd ..
    echo "✅ Package created using 7z command"
# Method 3: Try PowerShell (Windows with Git Bash)
elif command -v powershell.exe &> /dev/null; then
    powershell.exe -Command "Compress-Archive -Path 'package-temp\\*' -DestinationPath 'power-automate-package.zip' -Force"
    echo "✅ Package created using PowerShell"
# Method 4: Manual instructions
else
    echo "❌ No zip utility found!"
    echo ""
    echo "🔧 Manual Steps:"
    echo "1. Navigate to the 'package-temp' folder"
    echo "2. Select all contents (Microsoft.Flow folder)"
    echo "3. Right-click → 'Send to' → 'Compressed (zipped) folder'"
    echo "4. Name it 'power-automate-package.zip'"
    echo "5. Move it to the main project folder"
    echo ""
    echo "Or install zip: sudo apt install zip (Linux) or brew install zip (Mac)"
    exit 1
fi

# Clean up
rm -rf package-temp

echo "📦 This .zip file can be imported using 'Import package (legacy)' in Power Automate"
echo ""
echo "Import Instructions:"
echo "1. Go to Power Automate → My flows → Import → Import package (legacy)"
echo "2. Upload the .zip file"
echo "3. Configure connections during import"
echo "4. Set up parameters after import"
