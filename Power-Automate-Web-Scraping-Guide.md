# Power Automate Advanced Authenticated Web Scraping

This comprehensive solution is specifically designed for scraping tender/job advertisements from authenticated web portals like **TendSign supplier portals** that require login credentials and manual navigation steps to reach the target content.

## 📄 **Flow File:** `power-automate-advanced-authenticated-scraping.json`

This is the complete, production-ready Power Automate flow that handles the entire automated scraping process from login to CSV export.

## 🎯 **Complete Solution Features**

✅ **Authentication System** - Handles login forms, session management, and CSRF tokens  
✅ **Intelligent Navigation** - Multi-step navigation through complex portal structures  
✅ **Advanced Data Extraction** - Extracts 10+ fields from tender/job listings  
✅ **Pagination Support** - Automatically processes multiple pages of results  
✅ **Error Handling** - Comprehensive error detection and recovery  
✅ **CSV Export** - Saves results to OneDrive with timestamps  
✅ **Email Notifications** - Sends detailed success/error reports  
✅ **Scheduling** - Runs automatically on daily/weekly schedules  
✅ **Mobile Monitoring** - Track progress via Power Automate app  

## 🎯 Key Use Case

**Problem:** You need to regularly extract tender/job data from a supplier portal that:
- Requires login authentication
- Has multiple navigation steps to reach the content
- Displays paginated results
- Contains structured data in tables or cards

**Solution:** This automated flow handles the entire process:
1. **Authenticates** using your credentials
2. **Navigates** through the portal's menu structure
3. **Extracts** structured data from multiple pages
4. **Exports** results to Excel/CSV format
5. **Notifies** you when complete

## 📋 Flow Capabilities

### 🔐 Authentication & Session Management
- **Smart Login Detection** - Automatically finds and fills login forms
- **Session Persistence** - Maintains login state across multiple requests
- **CSRF Token Handling** - Automatically extracts and includes security tokens
- **Login Verification** - Confirms successful authentication before proceeding

### 🧭 Intelligent Navigation
- **Multi-step Navigation** - Handles complex menu structures and sub-pages
- **Dynamic Content Loading** - Waits for AJAX content and dynamic elements
- **Element Detection** - Uses multiple selector strategies for reliability
- **Progress Tracking** - Monitors navigation success at each step

### 📊 Advanced Data Extraction
**Automatically extracts key tender/job fields:**
- **Title/Name** - Tender or job title
- **Organization** - Company or agency posting
- **Description** - Full text description
- **Deadline** - Closing/submission date
- **Location** - Geographic location
- **Value/Budget** - Financial information
- **Category** - Sector or classification
- **Contact** - Contact person or details

### 📄 Pagination & Bulk Processing
- **Automatic Page Detection** - Finds "Next" buttons and pagination links
- **Bulk Processing** - Handles multiple pages of results
- **Rate Limiting** - Prevents server overload with configurable delays
- **Progress Monitoring** - Tracks pages processed and records extracted

## 🔧 Technical Implementation

### Authentication System

- **Form-based Login** - Handles username/password authentication
- **Session Management** - Maintains login cookies across requests
- **CSRF Token Support** - Automatically handles anti-CSRF tokens
- **Login Verification** - Confirms successful authentication

### Navigation Engine

- **Multi-step Navigation** - Configurable navigation steps
- **Element Waiting** - Waits for dynamic content to load
- **Click Simulation** - Simulates user interactions
- **Target Page Detection** - Confirms arrival at correct page

### Data Extraction

**Tender/Job Fields Extracted:**

- Tender Title
- Company/Organization
- Description
- Deadline/Closing Date
- Location
- Value/Budget
- Category/Sector
- Contact Information

### Pagination Handling

- **Automatic Page Detection** - Finds next page links
- **Configurable Page Limits** - Prevents infinite loops
- **Rate Limiting** - Delays between page requests
- **Progress Tracking** - Monitors scraping progress

## 🚀 Setup Instructions

### Prerequisites

1. Power Automate account with appropriate license
2. OneDrive for Business connection
3. Outlook connection (for email notifications)
4. TendSign or similar portal credentials

### Step 1: Import Flow

1. Open Power Automate (flow.microsoft.com)
2. Click "My flows" → "Import"
3. Upload `power-automate-advanced-authenticated-scraping.json`
4. Configure connections during import

### Step 2: Configure Authentication

1. Set up secure parameters:
   - `login_username`: Your portal username
   - `login_password`: Your portal password (stored securely)
   - `notification_email`: Email for reports
2. Update login URL in the flow configuration
3. Verify authentication selectors match your portal

### Step 3: Configure Navigation

Update the navigation steps in the flow:

```json
"navigation_steps": [
  {
    "step": 1,
    "action": "click",
    "selector": ".suppliers-menu",
    "wait_after": 2,
    "description": "Navigate to Suppliers section"
  },
  {
    "step": 2,
    "action": "click",
    "selector": ".tenders-link",
    "wait_after": 3,
    "description": "Navigate to Tenders page"
  }
]
```

### Step 4: Configure Data Selectors

Update selectors to match your portal's HTML structure:

```json
"selectors": {
  "tender_title": ".tender-title, .job-title, h3",
  "company": ".company-name, .organization",
  "description": ".tender-description, .job-description",
  "deadline": ".deadline, .closing-date",
  "location": ".location, .address",
  "value": ".tender-value, .budget",
  "category": ".category, .sector",
  "contact": ".contact-info, .contact-person"
}
}
```

## 📊 CSV Output Format

The flow generates CSV files with the following structure:

```csv
Title,Company,Description,Deadline,Location,Value,Category,Contact,Page_URL,Scraped_At,Status
"Road Construction Tender","Ministry of Transport","Construction of 5km highway section","2025-02-15","Oslo","$2,000,000","Construction","contact@ministry.no","https://portal.com/tender/123","2025-01-01T10:00:00Z","Success"
```

## ⚙️ Configuration Options

### Authentication Settings
```json
"auth_config": {
  "login_url": "https://tendsign.com/login",
  "username_field": "input[name='username']",
  "password_field": "input[name='password']",
  "submit_button": "input[type='submit']",
  "success_indicator": ".dashboard, .welcome"
}
```

### Navigation Configuration
```json
"navigation_config": {
  "navigation_steps": [
    {
      "step": 1,
      "action": "click",
      "selector": ".suppliers-menu",
      "wait_after": 2
    }
  ]
}
```

### Pagination Settings
```json
"pagination": {
  "next_button": ".next-page, .pagination-next",
  "max_pages": 10
}
```

## 🔍 Portal-Specific Selector Examples

### TendSign Portal
```json
"selectors": {
  "tender_title": ".tender-title, .advertisement-title",
  "company": ".client-name, .organization",
  "description": ".tender-description, .advertisement-text",
  "deadline": ".closing-date, .deadline",
  "location": ".location, .region",
  "value": ".estimated-value, .budget",
  "category": ".category, .tender-type",
  "contact": ".contact-person, .contact-email"
}
```

### Generic Government Portal
```json
"selectors": {
  "tender_title": "h2.title, .tender-name",
  "company": ".agency-name, .department",
  "description": ".description, .summary",
  "deadline": ".submission-deadline, .due-date",
  "location": ".project-location, .site",
  "value": ".contract-value, .estimated-cost",
  "category": ".procurement-type, .classification",
  "contact": ".procurement-officer, .contact-info"
}
```

## 🛡️ Error Handling

### Common Issues:
1. **HTTP 403/429 Errors:** Add user-agent headers, implement delays
2. **Element Not Found:** Verify selectors, add fallback logic
3. **Rate Limiting:** Increase delays between requests
4. **CORS Issues:** Use proxy services or alternative approaches

### Error Logging:
All flows include error logging with:
- URL that failed
- Error message
- Timestamp
- Retry attempt number

## 📧 Email Notifications

### Success Email Includes:
- Total URLs processed
- Successful extractions count
- Failed extractions count
- Output filename
- Execution timestamp

### Error Email Includes:
- Detailed error log
- Failed URLs
- Retry attempts
- Suggested fixes

## 🔄 Scheduling Options

### Manual Trigger:
- On-demand execution
- Custom parameters
- Testing and development

### Scheduled Trigger:
- Daily execution
- Configurable time
- Automated processing

### HTTP Trigger:
- External system integration
- API-like functionality
- Webhook support

## 📋 Best Practices

### 1. Respectful Scraping
- Add delays between requests
- Check robots.txt
- Respect rate limits
- Use appropriate user agents

### 2. Error Handling
- Implement retry logic
- Log all errors
- Provide fallback options
- Monitor execution

### 3. Data Quality
- Validate extracted data
- Clean HTML entities
- Handle missing elements
- Normalize text format

### 4. Performance
- Optimize selectors
- Minimize HTTP requests
- Use efficient parsing
- Monitor execution time

## 🔧 Troubleshooting

### Common Problems:

**1. Element Not Found**
- Check selector syntax
- Verify element exists
- Test with browser dev tools
- Consider dynamic content loading

**2. HTTP Errors**
- Verify URL accessibility
- Check authentication requirements
- Add proper headers
- Handle redirects

**3. CSV Format Issues**
- Escape quotes in data
- Handle newlines in text
- Use proper encoding
- Validate CSV structure

**4. Connection Errors**
- Verify OneDrive permissions
- Check Outlook connection
- Update connection credentials
- Test connections independently

## 🔍 Customization for TendSign Portal

### Identifying Portal Structure

1. **Login Page Analysis**
   - Open TendSign portal in browser
   - Right-click on login form → "Inspect Element"
   - Note the form selectors and field names

2. **Navigation Path Mapping**
   - After login, navigate manually to tender listings
   - Document each click/menu selection
   - Note the CSS selectors for each navigation element

3. **Data Structure Analysis**
   - Examine the tender listing page structure
   - Identify table rows, card elements, or list items
   - Note the CSS selectors for each data field

### Common TendSign Configurations

**Login Form Selectors:**
```json
{
  "login_form_selector": "form#loginForm, .login-form",
  "username_field": "input[name='username'], #username",
  "password_field": "input[name='password'], #password",
  "submit_button": "button[type='submit'], .btn-login"
}
```

**Navigation Selectors:**
```json
{
  "suppliers_menu": ".nav-suppliers, a[href*='suppliers']",
  "tenders_link": ".tenders-section, a[href*='tenders']",
  "search_results": ".tender-grid, .results-table"
}
```

**Data Extraction Selectors:**
```json
{
  "tender_row": ".tender-item, .row-tender, tr.tender",
  "title": ".tender-title, .title-cell, h3",
  "company": ".company-name, .client-name",
  "deadline": ".deadline, .closes-date",
  "value": ".tender-value, .budget-amount"
}
```

## 🛠️ Troubleshooting Guide

### Authentication Issues

**Problem:** Login fails or returns to login page
**Solutions:**
1. Check if portal uses CAPTCHA (not supported)
2. Verify username/password are correct
3. Check if portal requires 2FA (not supported)
4. Update login form selectors
5. Add delays after login submission

**Problem:** Session expires during scraping
**Solutions:**
1. Increase session timeout in configuration
2. Add session refresh logic
3. Check if portal has idle timeout

### Navigation Issues

**Problem:** Cannot find navigation elements
**Solutions:**
1. Update CSS selectors to match portal structure
2. Add wait times for dynamic content
3. Check if elements are inside frames/iframes
4. Verify elements are clickable (not hidden)

**Problem:** Pages load but content missing
**Solutions:**
1. Increase wait times after navigation
2. Look for loading indicators to wait for
3. Check if content loads via AJAX/JavaScript
4. Add multiple selector alternatives

### Data Extraction Issues

**Problem:** No data extracted or partial data
**Solutions:**
1. Verify data selectors match portal HTML
2. Check if data is in table vs. card format
3. Look for pagination that wasn't detected
4. Add debugging to see raw HTML structure

**Problem:** Extracted data contains HTML tags
**Solutions:**
1. Add text extraction (innerText vs innerHTML)
2. Clean HTML tags in post-processing
3. Use more specific selectors

### Performance Issues

**Problem:** Flow times out or runs slowly
**Solutions:**
1. Reduce page limits in pagination
2. Increase delays between requests
3. Process data in smaller batches
4. Optimize selectors for faster matching

## 🔧 Advanced Customization

### Adding New Data Fields

To extract additional fields:

1. **Identify the field in browser inspector**
2. **Add selector to configuration:**
```json
"selectors": {
  "existing_fields": "...",
  "new_field": ".new-field-selector, .alternative-selector"
}
```
3. **Update CSV headers**
4. **Add field to extraction logic**

### Handling Complex Pagination

For portals with complex pagination:

```json
"pagination": {
  "next_button": ".next-page, .pagination-next",
  "page_numbers": ".page-number",
  "current_page": ".current-page, .active",
  "last_page": ".last-page, .pagination-last",
  "max_pages": 20,
  "items_per_page": 50
}
```

### Adding Search Functionality

To search before scraping:

```json
"search_config": {
  "search_form": ".search-form, #searchForm",
  "search_input": "input[name='search'], #searchQuery",
  "search_button": "button[type='submit'], .search-btn",
  "search_terms": ["construction", "IT services", "consulting"]
}
```

### Custom Date Parsing

For different date formats:

```json
"date_parsing": {
  "deadline_formats": [
    "DD/MM/YYYY",
    "MM-DD-YYYY",
    "YYYY-MM-DD"
  ],
  "timezone": "UTC",
  "date_selectors": [".deadline", ".closing-date", ".expires"]
}
```

## 📧 Email Notifications

### Success Notification

The flow sends detailed success emails including:
- Total records extracted
- Number of pages processed
- Execution time and status
- Link to output file
- Summary of data fields

### Error Notification

Error emails include:
- Error details and stack trace
- Failed URL or navigation step
- Recommended troubleshooting steps
- Configuration suggestions

### Customizing Notifications

To modify email content:

1. **Update email template in flow**
2. **Add additional metrics**
3. **Include sample data**
4. **Add charts or visualizations**

## 🔄 Scheduling and Automation

### Daily Scheduling

The flow is configured to run daily at 9 AM:

```json
"triggers": {
  "Recurrence": {
    "frequency": "Day",
    "interval": 1,
    "schedule": {
      "hours": ["09"]
    }
  }
}
```

### Custom Scheduling

For different schedules:

**Weekly (Mondays):**
```json
"frequency": "Week",
"interval": 1,
"schedule": {
  "weekDays": ["Monday"],
  "hours": ["09"]
}
```

**Multiple times per day:**
```json
"frequency": "Day",
"interval": 1,
"schedule": {
  "hours": ["09", "13", "17"]
}
```

## 📊 Output Formats

### CSV Export

Default output includes:
- Structured data with headers
- Timestamp columns
- Source URL tracking
- Data validation status

### Excel Export

For Excel output, add:
- Multiple worksheets
- Formatting and styling
- Data validation
- Charts and summaries

### Database Integration

For database storage:
- Add SQL connector
- Create table schema
- Handle duplicates
- Add indexing

## 🚀 Best Practices

1. **Start Small** - Test with a few pages before full automation
2. **Monitor Regularly** - Check logs and output quality
3. **Update Selectors** - Portals change; update selectors accordingly
4. **Rate Limiting** - Respect server resources with delays
5. **Error Handling** - Plan for failures and have fallback strategies
6. **Data Quality** - Validate extracted data for completeness
7. **Backup Configuration** - Save working configurations
8. **Documentation** - Document customizations for future reference

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review Power Automate logs
3. Test selectors in browser developer tools
4. Start with basic configuration and add complexity gradually
5. Consider portal-specific authentication requirements

---

## 📋 **Summary**

This **single Power Automate flow** (`power-automate-advanced-authenticated-scraping.json`) provides a complete solution for automated tender/job scraping from authenticated portals like TendSign.

### **Key Capabilities:**
- **🔐 Secure Authentication** - Handles login forms and session management
- **🧭 Smart Navigation** - Navigates complex portal structures automatically  
- **📊 Data Extraction** - Extracts comprehensive tender/job information
- **📄 Pagination** - Processes multiple pages of results
- **💾 CSV Export** - Saves structured data to OneDrive
- **📧 Notifications** - Sends detailed email reports
- **🔄 Scheduling** - Runs automatically on your schedule
- **🛠️ Error Handling** - Robust error detection and recovery

### **Files Included:**
- `power-automate-advanced-authenticated-scraping.json` - Main flow file
- `Power-Automate-Web-Scraping-Guide.md` - This comprehensive guide
- `Quick-Setup-Guide.md` - Fast setup instructions

### **Next Steps:**
1. **Import** the flow using the Quick Setup Guide
2. **Configure** your portal credentials and selectors
3. **Test** with a few pages to validate functionality
4. **Schedule** for regular automated runs
5. **Monitor** via email notifications and Power Automate app

**Note:** This flow requires a Power Automate license that supports HTTP connectors and may need approval for external connections in some organizations.
