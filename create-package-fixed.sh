#!/bin/bash

echo "Creating Power Automate package for import..."

# Create temporary directory structure
rm -rf package-temp
mkdir -p package-temp/Microsoft.Flow/flows
mkdir -p package-temp/Microsoft.Flow/connections

# Copy flow file to package structure
cp power-automate-advanced-authenticated-scraping.json package-temp/Microsoft.Flow/flows/

# Create a proper manifest.json for Power Automate
cat > package-temp/Microsoft.Flow/manifest.json << 'EOF'
{
  "packageSchemaVersion": "1.0",
  "flowDefinition": {
    "displayName": "Advanced Authenticated Web Scraping",
    "description": "Automated scraping for authenticated portals like TendSign",
    "creator": "User",
    "sourceEnvironment": "Default"
  }
}
EOF

# Create package info file
cat > package-temp/Microsoft.Flow/packageInfo.json << 'EOF'
{
  "name": "Advanced Authenticated Web Scraping",
  "description": "Automated scraping for authenticated portals",
  "version": "1.0.0",
  "publisher": "User",
  "resources": [
    {
      "type": "Microsoft.Flow/flows",
      "suggestedCreationType": "New"
    }
  ]
}
EOF

# Create zip file using PowerShell (most reliable on Windows)
echo "Creating .zip package..."

if command -v powershell.exe &> /dev/null; then
    powershell.exe -Command "Compress-Archive -Path 'package-temp\\*' -DestinationPath 'power-automate-package.zip' -Force"
    echo "✅ Package created using PowerShell"
else
    echo "❌ PowerShell not available!"
    echo "Please create the package manually using the folder structure in 'package-temp'"
    exit 1
fi

# Clean up
rm -rf package-temp

echo "📦 Package created: power-automate-package.zip"
echo "📋 Package contents:"
echo "  - Microsoft.Flow/flows/power-automate-advanced-authenticated-scraping.json"
echo "  - Microsoft.Flow/manifest.json"
echo "  - Microsoft.Flow/packageInfo.json"
echo ""
echo "Import Instructions:"
echo "1. Go to Power Automate → My flows → Import → Import package (legacy)"
echo "2. Upload the .zip file"
echo "3. Configure connections during import"
echo "4. Set up parameters after import"
