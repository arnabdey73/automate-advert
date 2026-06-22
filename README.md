# Automated Advertisement Data Extraction System

## Overview
This project provides comprehensive automation solutions for extracting tender/job advertisement data from authenticated portals like TendSign. The system includes both Excel data processing and web scraping capabilities with Power Automate integration.

## 🚀 **Main Solutions**

### 1. **Power Automate Web Scraping** ⭐ **RECOMMENDED**
Advanced authenticated web scraping flow for TendSign and similar portals.

**File:** `power-automate-advanced-authenticated-scraping.json`

**Features:**
- **🔐 Secure Authentication** - Handles login forms and session management
- **🧭 Smart Navigation** - Multi-step navigation through complex portals
- **📊 Advanced Data Extraction** - Extracts 10+ tender/job fields
- **📄 Pagination Support** - Processes multiple pages automatically
- **💾 CSV Export** - Saves structured data to OneDrive
- **📧 Email Notifications** - Detailed success/error reports
- **🔄 Scheduling** - Daily/weekly automated runs
- **🛠️ Error Recovery** - Robust error handling and retry logic

**Documentation:**
- `Power-Automate-Web-Scraping-Guide.md` - Comprehensive setup guide
- `Quick-Setup-Guide.md` - Fast setup instructions

### 2. **Excel Data Processing**
Flexible Excel data extraction and processing system.

**File:** `extract_csv.py`

**Features:**
- **Flexible Data Extraction** - Handles various Excel formats
- **Interactive Mode** - User-friendly column selection
- **Command-line Mode** - Automated processing
- **Error Handling** - Robust file and data validation
- **Styled Output** - Color-coded Excel reports

## 🎯 **Target Use Cases**

### **TendSign Portal Scraping**
- Extract tender/job advertisements from authenticated portals
- Navigate complex multi-step portal structures
- Process paginated results automatically
- Export structured data for analysis

### **Excel Data Processing**
- Process exported Excel files from various sources
- Clean and structure advertisement data
- Handle variable column formats
- Generate formatted reports

## 📋 **Quick Start**

### **Power Automate Setup (10 minutes)**

**RECOMMENDED: Manual Creation Method**

1. **Follow the guide:** `MANUAL-FLOW-CREATION.md`
2. **More reliable** - No import or package issues
3. **Customizable** - Easy to modify for your portal
4. **Step-by-step** - Clear instructions for each action

**Alternative: Package Import (if manual fails)**

1. **Create Package:** Run `./create-minimal-package.sh`
2. **Import Flow:** Go to Power Automate → My flows → Import → Import package (legacy)
3. **Configure:** Set portal credentials and test authentication

**⚠️ Note:** Package import has been having issues. Manual creation is now the recommended and most reliable method.

### **Excel Processing Setup**

1. Install dependencies: `pip install -r requirements.txt`
2. Run: `python extract_csv.py your_file.xlsx`
3. Follow interactive prompts

## 🔧 **Technical Implementation**

**Usage:**
```bash
## 🔧 **Technical Implementation**

### **Power Automate Flow Architecture**
- **Authentication Layer** - Secure login with session management
- **Navigation Engine** - Multi-step portal navigation
- **Data Extraction** - Advanced field extraction with fallback selectors
- **Pagination Handler** - Automatic page processing
- **Export System** - CSV generation and OneDrive storage
- **Notification System** - Email reporting and monitoring

### **Excel Processing System**
- **File Handler** - Supports various Excel formats
- **Data Parser** - Flexible column mapping
- **Interactive Interface** - User-friendly selection process
- **Output Generator** - Styled Excel reports

## 📦 **Installation**

### **Power Automate Setup**

1. **Prerequisites:**
   - Power Automate account (Premium or Per User license)
   - OneDrive for Business access
   - Outlook/Office 365 access

2. **Import Process:**
   - Create .zip package using `./create-package.sh`
   - Use "Import package (legacy)" in Power Automate
   - Configure portal credentials and connections
   - Test authentication

**⚠️ Important:** Power Automate doesn't support direct JSON import. Use the .zip package method described in the Quick Setup Guide.

### **Excel Processing Setup**
1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Setup Script:**
   ```bash
   bash setup.sh          # Linux/Mac
   ```

## 🚀 **Usage**

### **Power Automate Flow**

1. **Import** the flow using the .zip package method (see Quick Setup Guide)
2. **Configure** your portal credentials in parameters
3. **Test** authentication and navigation
4. **Schedule** for regular automated runs
5. **Monitor** via email notifications

### **Excel Processing**
1. **Interactive Mode:**
   ```bash
   python extract_csv.py your_file.xlsx
   ```

2. **Command-line Mode:**
   ```bash
   python extract_csv.py input.xlsx --output output.xlsx --columns "Title,Company,Date"
   ```

## 📊 **Output Formats**

### **Power Automate CSV Output**
```csv
Title,Company,Description,Deadline,Location,Value,Category,Contact,Reference,Status,Source_URL,Page_Number,Scraped_At
```

### **Excel Processing Output**
- **Structured Data** - Clean column mapping
- **Styled Format** - Color-coded headers
- **Metadata** - Processing information
- **Validation** - Data quality checks

## 🛠️ **Configuration**

### **Power Automate Parameters**
```json
{
  "tendsign_username": "your-username",
  "tendsign_password": "your-password", 
  "portal_base_url": "https://your-portal.tendsign.com",
  "max_pages_to_scrape": 10,
  "notification_email": "reports@company.com"
}
```

### **Selector Customization**
Update selectors in the flow configuration to match your portal structure:
```json
{
  "selectors": {
    "tender_title": ".tender-title, .job-title, h3",
    "company": ".company-name, .organization",
    "deadline": ".deadline, .closing-date"
  }
}
```

## Output

- **CSV Files**: Data is saved to `filtered_ads_data.csv` with UTF-8 encoding
- **Console Logging**: Detailed information about the extraction process
- **Debug Information**: Element detection status, extraction methods used, and error details

## File Structure

```text
automate-advert/
├── extract-tbody-playwright.py   # Playwright implementation (recommended)
├── extract-tbody.py              # Selenium implementation
├── requirements.txt               # Python dependencies
├── setup.sh                      # Linux/Mac setup script
├── setup.bat                     # Windows setup script
├── test_improvements.py          # Test utilities and validation
├── README.md                     # This documentation
└── filtered_ads_data.csv         # Output file (created after running)
```

## Technical Details

### CSS Selector Used

The scripts target the specific publication table using:

```css
#ctl00_Body_ctl00_dlst_Publication
```

### Browser Support

## 🔍 **Troubleshooting**

### **Power Automate Issues**
- **Authentication Failures** - Check credentials and portal URL
- **Navigation Problems** - Update selectors for portal structure
- **Data Extraction Issues** - Verify field selectors match HTML
- **Rate Limiting** - Increase delays between requests

### **Excel Processing Issues**
- **File Format Errors** - Ensure file is valid Excel format
- **Column Mapping** - Verify column names match expected format
- **Memory Issues** - Process large files in smaller chunks

## 📞 **Support**

### **Getting Help**
1. **Check Documentation** - Review the comprehensive guides
2. **Test Selectors** - Use browser developer tools
3. **Monitor Logs** - Check Power Automate execution history
4. **Start Simple** - Begin with basic configuration

### **Files for Support**
- `Power-Automate-Web-Scraping-Guide.md` - Detailed troubleshooting
- `Quick-Setup-Guide.md` - Fast setup instructions
- Flow execution logs from Power Automate

## 🚀 **Next Steps**

### **Getting Started**
1. **Review Documentation** - Read the Quick Setup Guide
2. **Import Flow** - Use the provided JSON file
3. **Configure Credentials** - Set up portal authentication
4. **Test Authentication** - Verify login works
5. **Schedule Automation** - Set up regular runs
6. **Monitor Results** - Check email notifications

### **Advanced Usage**
- **Custom Selectors** - Adapt to different portal structures
- **Database Integration** - Connect to SQL databases
- **API Integration** - Send data to external systems
- **Multi-portal Support** - Handle different portal types

---

## 📋 **Project Files**

### **Main Solutions**
- `power-automate-advanced-authenticated-scraping.json` - Complete Power Automate flow
- `extract_csv.py` - Excel data processing script
- `extract-tbody.py` - Direct web scraping script

### **Documentation**
- `Power-Automate-Web-Scraping-Guide.md` - Comprehensive guide
- `Quick-Setup-Guide.md` - Fast setup instructions  
- `README.md` - This overview document

### **Support Files**
- `requirements.txt` - Python dependencies
- `setup.sh` - Automated setup script
- `Assignment_1.xlsx`, `Assignment_2.xlsx` - Sample data files

---

**🎯 Recommended Approach:** Start with the Power Automate flow for automated, scheduled scraping of authenticated portals. Use the Excel processing scripts for one-time data cleanup and analysis.

```bash
python test_improvements.py
```

## Support

This project is designed for extracting public advertisement data from TendSign. Ensure you comply with the website's terms of service and robots.txt when using these scripts.

### Getting Help

1. Check the console output for debug information
2. Run `python test_improvements.py` to validate your setup
3. Try the Playwright version if Selenium is having issues
4. Ensure you're logged in and on the correct page before extraction
