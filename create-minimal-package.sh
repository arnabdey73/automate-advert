#!/bin/bash

echo "Creating minimal Power Automate package..."

# Remove old package if exists
rm -f power-automate-package.zip

# Create the most basic package structure
mkdir -p minimal-package

# Just copy the flow file directly
cp power-automate-advanced-authenticated-scraping.json minimal-package/

# Create the zip with just the flow file
powershell.exe -Command "Compress-Archive -Path 'minimal-package\\*' -DestinationPath 'power-automate-package.zip' -Force"

# Clean up
rm -rf minimal-package

echo "✅ Minimal package created: power-automate-package.zip"
echo ""
echo "🔄 Try these import methods in order:"
echo "1. My flows → Import → Browse (select the .zip file)"
echo "2. My flows → Import → Import package (legacy)"
echo "3. My flows → New flow → Import → Upload file"
echo ""
echo "If ALL import methods fail, use the manual creation method below."
