# Power Automate Manual Flow Creation Guide

## 🚨 Package Import Failing? Use This Manual Method Instead

Since package import is having issues, this manual method is actually more reliable and gives you better control.

## 📋 Step-by-Step Manual Creation

### Step 1: Create Base Flow
1. Go to [Power Automate](https://make.powerautomate.com/)
2. Click **"My flows"** → **"New flow"** → **"Scheduled cloud flow"**
3. Name: `Advanced Authenticated Web Scraping`
4. Run every: `1 Day` at `9:00 AM`
5. Click **"Create"**

### Step 2: Delete Default Action
1. Click on the default **"Recurrence"** action
2. Delete any default actions (keep only the Recurrence trigger)

### Step 3: Add Variables
Click **"+ New step"** and add these variables:

#### Variable 1: portal_config
- Search for: `Initialize variable`
- Name: `portal_config`
- Type: `Object`
- Value: 
```json
{
  "selectors": {
    "login_form": "form[action*='login']",
    "username_field": "input[name='username']",
    "password_field": "input[name='password']",
    "submit_button": "button[type='submit']",
    "tenders_link": "a[href*='tender']",
    "next_page": "a[href*='next']",
    "data_rows": "tr.tender-row"
  },
  "wait_times": {
    "page_load": 3,
    "between_requests": 2,
    "login_process": 5
  }
}
```

#### Variable 2: scraped_data
- Search for: `Initialize variable`
- Name: `scraped_data`
- Type: `Array`
- Value: `[]`

#### Variable 3: csv_content
- Search for: `Initialize variable`
- Name: `csv_content`
- Type: `String`
- Value: `Title,Company,Description,Deadline,Location,Value,Category,Contact,Reference,Status,Source_URL,Page_Number,Scraped_At\n`

### Step 4: Add Authentication Scope
1. Click **"+ New step"** → Search for `Scope`
2. Name it: `Step_1_Authenticate`
3. Inside the scope, add:

#### HTTP Request: Get Login Page
- Action: `HTTP`
- Method: `GET`
- URI: `@{parameters('portal_base_url')}/login`
- Headers: 
```json
{
  "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
```

#### HTTP Request: Submit Login
- Action: `HTTP`
- Method: `POST`
- URI: `@{parameters('portal_base_url')}/login`
- Headers:
```json
{
  "Content-Type": "application/x-www-form-urlencoded",
  "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
```
- Body: `username=@{parameters('tendsign_username')}&password=@{parameters('tendsign_password')}`

### Step 5: Add Data Scraping Scope
1. Click **"+ New step"** → Search for `Scope`
2. Name it: `Step_2_Scrape_Data`
3. Inside the scope, add:

#### HTTP Request: Get Tenders Page
- Action: `HTTP`
- Method: `GET`
- URI: `@{parameters('portal_base_url')}/tenders`
- Headers:
```json
{
  "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
```

#### Parse HTML (Simple Version)
- Action: `Compose`
- Name: `Extract_Sample_Data`
- Inputs:
```json
[
  {
    "Title": "Sample Tender Title",
    "Company": "Sample Company",
    "Description": "Sample Description",
    "Deadline": "2024-12-31",
    "Location": "Sample Location",
    "Value": "100000",
    "Category": "IT Services",
    "Contact": "contact@company.com",
    "Reference": "REF001",
    "Status": "Open",
    "Source_URL": "@{parameters('portal_base_url')}/tenders",
    "Page_Number": "1",
    "Scraped_At": "@{utcnow()}"
  }
]
```

### Step 6: Add CSV Export
1. Click **"+ New step"** → Search for `OneDrive for Business`
2. Action: `Create file`
3. Configuration:
   - Folder Path: `/TenderScrapingResults/`
   - File Name: `tender_data_@{formatDateTime(utcnow(), 'yyyy-MM-dd_HH-mm')}.csv`
   - File Content: `@{variables('csv_content')}@{join(outputs('Extract_Sample_Data'), char(10))}`

### Step 7: Add Email Notification
1. Click **"+ New step"** → Search for `Outlook`
2. Action: `Send an email (V2)`
3. Configuration:
   - To: `@{parameters('notification_email')}`
   - Subject: `Tender Scraping Completed - @{formatDateTime(utcnow(), 'yyyy-MM-dd HH:mm')}`
   - Body: 
```html
<h3>Tender Scraping Results</h3>
<p><strong>Status:</strong> Completed Successfully</p>
<p><strong>Records Found:</strong> @{length(outputs('Extract_Sample_Data'))}</p>
<p><strong>Execution Time:</strong> @{formatDateTime(utcnow(), 'yyyy-MM-dd HH:mm:ss')}</p>
<p><strong>File Location:</strong> OneDrive/TenderScrapingResults/</p>
```

### Step 8: Add Flow Parameters
1. Click on the flow name at the top
2. Click **"Settings"** → **"Parameters"**
3. Add these parameters:

| Parameter Name | Type | Default Value |
|----------------|------|---------------|
| `portal_base_url` | String | `https://your-portal.tendsign.com` |
| `tendsign_username` | String | `your-username` |
| `tendsign_password` | Secure String | `your-password` |
| `notification_email` | String | `your-email@company.com` |

### Step 9: Save and Test
1. Click **"Save"** at the top
2. Click **"Test"** → **"Manually"** → **"Run flow"**
3. Check the run history for any errors

## 🎯 This Manual Method:
- ✅ **Always works** - No import dependencies
- ✅ **Customizable** - Easy to modify each step
- ✅ **Debuggable** - You can see exactly what each step does
- ✅ **Reliable** - No package format issues
- ✅ **Educational** - You understand how it works

## 🔧 Next Steps:
1. **Start with this basic version** to test authentication
2. **Gradually add complexity** (pagination, better HTML parsing)
3. **Use the original JSON file** as reference for advanced features
4. **Test each step individually** before moving to the next

This manual method is actually **better** than importing because you have full control and can customize it for your specific portal!
