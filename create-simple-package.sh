#!/bin/bash

echo "Creating simplified Power Automate package..."

# Remove old package if exists
rm -f power-automate-package.zip

# Create the package structure manually
mkdir -p temp-package/Microsoft.Flow/flows

# Copy the flow file
cp power-automate-advanced-authenticated-scraping.json temp-package/Microsoft.Flow/flows/

# Create a minimal manifest
cat > temp-package/Microsoft.Flow/manifest.json << 'EOF'
{
  "packageSchemaVersion": "1.0"
}
EOF

# Create the zip using PowerShell with proper compression
powershell.exe -Command "
\$compress = @{
    Path = 'temp-package\\Microsoft.Flow'
    CompressionLevel = 'Optimal'
    DestinationPath = 'power-automate-package.zip'
}
Compress-Archive @compress -Force
"

# Clean up
rm -rf temp-package

echo "✅ Simplified package created: power-automate-package.zip"
echo ""
echo "🔧 Alternative Import Methods:"
echo "1. Try 'Import package (legacy)' first"
echo "2. If that fails, try regular 'Import' option"
echo "3. If both fail, use manual flow creation (see guide)"
