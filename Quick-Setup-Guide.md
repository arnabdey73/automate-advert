# Quick Setup Guide: Advanced Authenticated Web Scraping

## 🚀 Quick Start for TendSign Portal Scraping

This guide will get you up and running with the **power-automate-advanced-authenticated-scraping.json** flow for scraping tender data from authenticated portals.

## 📋 What You Get

**Single Complete Solution:** One comprehensive Power Automate flow that handles:
- ✅ **Login Authentication** - Secure credential handling
- ✅ **Multi-step Navigation** - Complex portal navigation  
- ✅ **Data Extraction** - 10+ tender/job fields
- ✅ **Pagination** - Multiple pages automatically
- ✅ **CSV Export** - Structured data to OneDrive
- ✅ **Email Reports** - Success/error notifications
- ✅ **Scheduling** - Daily/weekly automation
- ✅ **Error Recovery** - Robust error handling

### 📋 Prerequisites Checklist

- [ ] Power Automate account (Premium or Per User license)
- [ ] OneDrive for Business access
- [ ] Outlook/Office 365 access
- [ ] TendSign portal credentials
- [ ] Admin approval for HTTP connectors (if required)

### 🔧 Setup Steps

#### 1. Import the Flow

**⚠️ Important:** Package import is having issues in Power Automate. **Manual creation is now the recommended method.**

**Method 1: Manual Creation - RECOMMENDED ✅**

1. **Use the dedicated guide:** `MANUAL-FLOW-CREATION.md`
2. **More reliable** - No import dependencies or package format issues
3. **Customizable** - Easy to modify for your specific portal
4. **Debuggable** - You can see exactly what each step does
5. **Educational** - You understand how the flow works

**Method 2: Package Import (if you want to try)**

1. Try the minimal package: `./create-minimal-package.sh`
2. Go to **"My flows"** → **"Import"** → **"Import package (legacy)"**
3. Upload the generated `power-automate-package.zip` file
4. Configure connections during import
5. Set up flow parameters

**Method 3: Copy from JSON Reference**

1. Create a new scheduled flow manually
2. Use `power-automate-advanced-authenticated-scraping.json` as reference
3. Copy the logic and configurations step by step

**After Creating the Flow:**
- Set up connections for OneDrive for Business and Outlook
- Configure the flow parameters (see next step)

#### 2. Configure Parameters
After importing, edit the flow and set these parameters:

| Parameter | Description | Example |
|-----------|-------------|---------|
| `tendsign_username` | Your portal username | `john.doe@company.com` |
| `tendsign_password` | Your portal password | `YourSecurePassword123` |
| `notification_email` | Email for reports | `reports@company.com` |
| `portal_base_url` | Portal base URL | `https://your-portal.tendsign.com` |
| `max_pages_to_scrape` | Max pages to process | `10` |

#### 3. Test Authentication
1. Click **"Test"** → **"Manually"**
2. Monitor the **"Step_1_Authenticate"** section
3. Verify successful login in the execution history

#### 4. Customize Selectors
If the default selectors don't work, update the `portal_config` variable:

```json
{
  "selectors": {
    "login_form": "YOUR_LOGIN_FORM_SELECTOR",
    "username_field": "YOUR_USERNAME_FIELD_SELECTOR",
    "password_field": "YOUR_PASSWORD_FIELD_SELECTOR",
    "submit_button": "YOUR_SUBMIT_BUTTON_SELECTOR"
  }
}
```

### 🔍 Finding the Right Selectors

#### Method 1: Browser Inspector
1. Open your TendSign portal
2. Right-click on login form → **"Inspect Element"**
3. Note the `id`, `class`, or `name` attributes
4. Create CSS selectors (e.g., `#username`, `.login-form`)

#### Method 2: Common Patterns
Try these common selector patterns:

**Login Form:**
- `form[action*='login']`
- `#loginForm`
- `.login-form`

**Username Field:**
- `input[name='username']`
- `input[name='email']`
- `#username`

**Password Field:**
- `input[name='password']`
- `#password`

**Submit Button:**
- `button[type='submit']`
- `input[type='submit']`
- `.btn-login`

### 📦 Creating .zip Package for Legacy Import

The easiest way to import the flow is using the .zip package method:

#### **Using the Script (Recommended):**

1. Run `./create-package.sh` in your project folder
2. The script will automatically detect available zip utilities and create `power-automate-package.zip`
3. Use this .zip file with "Import package (legacy)" in Power Automate

**The script supports multiple zip methods:**
- `zip` command (Linux/Mac/Git Bash)
- `7z` command (if 7-Zip is installed)
- PowerShell `Compress-Archive` (Windows)
- Manual instructions if none are available

#### **Manual Package Creation (if script doesn't work):**

1. **Create folder structure:**
   ```
   package-temp/
   ├── Microsoft.Flow/
   │   ├── flows/
   │   │   └── power-automate-advanced-authenticated-scraping.json
   │   └── manifest.json
   ```

2. **Copy files:**
   - Copy `power-automate-advanced-authenticated-scraping.json` to `package-temp/Microsoft.Flow/flows/`
   - Copy `manifest.json` to `package-temp/Microsoft.Flow/`

3. **Create .zip file:**
   - **Command line:** `cd package-temp && zip -r ../power-automate-package.zip *`
   - **GUI:** Select all contents of `package-temp/` → Right-click → Create archive/zip

4. **Import using:** My flows → Import → Import package (legacy)

**⚠️ Troubleshooting:**
- The script will automatically try different zip methods
- If all methods fail, it will provide manual instructions
- If you don't see "Import package (legacy)" - Try using "Import" and look for package options
- The .zip file must contain the exact folder structure shown above

### 🚨 Package Import Troubleshooting

#### Import Error: 400 Bad Request
**Problem:** Getting "400 Bad Request" error when uploading .zip package
**Common Causes:**
- Incorrect package structure
- Missing or malformed manifest files
- Incompatible package format

**Solutions:**
1. **Try the fixed package script:**
   ```bash
   ./create-package-fixed.sh
   ```

2. **Try the simplified package:**
   ```bash
   ./create-simple-package.sh
   ```

3. **Verify package structure:**
   - Extract your .zip file and check it contains:
   ```
   Microsoft.Flow/
   ├── flows/
   │   └── power-automate-advanced-authenticated-scraping.json
   ├── manifest.json
   └── packageInfo.json (optional)
   ```

4. **Alternative import methods:**
   - Try regular "Import" instead of "Import package (legacy)"
   - Use "Create from blank" and manually recreate the flow
   - Export an existing simple flow to see the correct package format

5. **Browser troubleshooting:**
   - Clear browser cache and cookies
   - Try a different browser (Chrome/Edge)
   - Disable browser extensions
   - Check if you're in the correct environment

#### Still Having Issues?
If package import continues to fail, use **Method 2: Manual Creation** from the guide above. This is more reliable and gives you full control over the flow creation process.

### 📊 Expected Output

The flow will create a CSV file in your OneDrive with these columns:
- **Title** - Tender/opportunity title
- **Company** - Organization posting
- **Description** - Tender description
- **Deadline** - Submission deadline
- **Location** - Geographic location
- **Value** - Budget/value
- **Category** - Sector/type
- **Contact** - Contact information
- **Reference** - Reference number
- **Status** - Current status
- **Source_URL** - Portal URL
- **Page_Number** - Page scraped from
- **Scraped_At** - Timestamp

### 🚨 Troubleshooting

#### Authentication Issues
**Problem:** Login fails
**Solution:** 
1. Check username/password
2. Verify portal URL is correct
3. Check if portal requires 2FA (not supported)
4. Update login form selectors

#### Navigation Issues
**Problem:** Can't find tenders page
**Solution:**
1. Update navigation selectors in `portal_config`
2. Check if portal structure has changed
3. Verify wait times are sufficient

#### No Data Extracted
**Problem:** CSV file is empty or has headers only
**Solution:**
1. Update data extraction selectors
2. Check if data is in table vs. card format
3. Verify pagination is working

### 📧 Email Notifications

You'll receive two types of emails:

#### Success Email
- Total records extracted
- Pages processed
- Execution time
- Link to output file

#### Error Email
- Error details
- Failed step
- Troubleshooting suggestions

### 🔄 Scheduling

The flow runs **daily at 9:00 AM** by default. To change:

1. Edit the flow
2. Click on **"Recurrence"** trigger
3. Modify frequency/time

### 📱 Mobile Monitoring

Install the Power Automate mobile app to:
- Monitor flow runs
- View execution history
- Get push notifications
- Manually trigger flows

### 🔐 Security Best Practices

1. **Secure Parameters**: Always use `securestring` type for passwords
2. **Connection Security**: Use service accounts with minimum permissions
3. **Access Control**: Limit flow access to authorized users
4. **Regular Updates**: Update selectors when portal changes
5. **Monitoring**: Monitor execution logs for suspicious activity

### 📞 Support

If you need help:
1. Check the execution history in Power Automate
2. Look for error messages in failed runs
3. Test selectors in browser developer tools
4. Start with basic configuration and add complexity
5. Contact your IT admin for connector approvals

---

## 🔧 **Step-by-Step Manual Flow Creation**

Since Power Automate doesn't support direct JSON import, here's how to manually create the flow:

### **1. Create the Base Flow**
1. Go to [Power Automate](https://flow.microsoft.com)
2. Click **"My flows"** → **"New flow"** → **"Scheduled cloud flow"**
3. Name: "Advanced Authenticated Web Scraping"
4. Run every: **1 Day** at **9:00 AM**
5. Click **"Create"**

### **2. Add Variables (Initialize Variables)**
Delete the default action and add these variables:

**Variable 1: portal_config**
- Action: **"Initialize variable"**
- Name: `portal_config`
- Type: **Object**
- Value: Copy the `portal_config` object from the JSON file

**Variable 2: session_state**
- Action: **"Initialize variable"**
- Name: `session_state`
- Type: **Object**
- Value: Copy the `session_state` object from the JSON file

**Variable 3: scraped_data**
- Action: **"Initialize variable"**
- Name: `scraped_data`
- Type: **Array**
- Value: `[]`

**Variable 4: csv_content**
- Action: **"Initialize variable"**
- Name: `csv_content`
- Type: **String**
- Value: `"Title,Company,Description,Deadline,Location,Value,Category,Contact,Reference,Status,Source_URL,Page_Number,Scraped_At\n"`

### **3. Add Authentication Steps**
1. **Add Scope**: Name it "Step_1_Authenticate"
2. **Inside the scope, add HTTP action**: "Get Login Page"
   - Method: **GET**
   - URI: Use the login URL from your portal
   - Headers: Copy from JSON file
3. **Add Compose action**: "Extract Session Info"
4. **Add HTTP action**: "Submit Login"
   - Method: **POST**
   - Headers and body: Copy from JSON file
5. **Add Condition**: Check if login was successful

### **4. Add Navigation Steps**
1. **Add Scope**: Name it "Step_2_Navigate_to_Tenders"
2. **Add HTTP actions** for each navigation step
3. **Add delays** between navigation steps

### **5. Add Data Extraction**
1. **Add Scope**: Name it "Step_3_Scrape_With_Pagination"
2. **Add Until loop** for pagination
3. **Add HTTP actions** to get each page
4. **Add data processing** actions

### **6. Add Export Actions**
1. **Add OneDrive action**: "Create file"
   - File path: `/TenderScrapingResults/`
   - File content: Use the `csv_content` variable
2. **Add Outlook action**: "Send an email"
   - Configure success email template

### **7. Configure Flow Parameters**
1. Go to flow settings
2. Add these parameters:
   - `tendsign_username` (secure string)
   - `tendsign_password` (secure string)
   - `notification_email` (string)
   - `portal_base_url` (string)
   - `max_pages_to_scrape` (integer)

**💡 Tip:** Use the JSON file as a reference for exact configurations, headers, and logic for each step.

---

**🎯 Pro Tip:** Start with a small `max_pages_to_scrape` value (like 2-3) during testing to avoid overwhelming the portal and to speed up debugging.

---

**✅ Success Criteria:** You'll know it's working when you receive a success email with extracted data and can find the CSV file in your OneDrive `TenderScrapingResults` folder.
