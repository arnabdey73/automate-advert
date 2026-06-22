from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException
import pandas as pd
import time

# --- CONFIG ---
TARGET_KEYWORDS = ["Systemutvecklare", "Postgres", "databaskunskap", "kommun"]
OUTPUT_FILE = "filtered_ads_data.csv"

# Timeout settings (in seconds)
PAGE_LOAD_TIMEOUT = 30
ELEMENT_WAIT_TIMEOUT = 15
TBODY_WAIT_TIMEOUT = 10
CLICK_DELAY = 3

# --- SETUP ---
options = webdriver.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
driver = webdriver.Chrome(options=options)
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
driver.get("https://tendsign.com/supplier/start.aspx")

print("🔍 Checking page status...")
# Check if we're on the login page
if "logga in" in driver.page_source.lower() or "login" in driver.page_source.lower():
    print("⚠️ You are on the login page. Please log in first.")
elif "loggats ut" in driver.page_source.lower():
    print("⚠️ You have been logged out. Please log in again.")
else:
    print("✅ Page loaded successfully.")

input("🔐 Please login and navigate to the advertisement page. Then press ENTER...")

# Wait a moment for the page to load after user presses ENTER
time.sleep(2)

# Check again if we're on the correct page
print("🔍 Verifying we're on the correct page...")
if "publication" in driver.page_source.lower() or "annons" in driver.page_source.lower():
    print("✅ Appears to be on the advertisements page.")
else:
    print("⚠️ May not be on the correct page. Please ensure you're on the advertisements page.")
    user_continue = input("Continue anyway? (y/n): ")
    if user_continue.lower() != 'y':
        driver.quit()
        exit()

# Try multiple strategies to find ad elements
def find_ad_elements(driver, wait_time=ELEMENT_WAIT_TIMEOUT):
    """Try multiple selectors to find advertisement elements using XPath, JS Path, and CSS recursively."""
    print("🔍 Looking for advertisement elements...")
    
    # Define all possible publication table selectors with different methods
    table_selectors = [
        # XPath selectors
        ("xpath", "//table[@id='ctl00_Body_ctl00_Table_Publication']", "XPath Table_Publication"),
        ("xpath", "//table[@id='ctl00_Body_ctl00_dlst_Publication']", "XPath dlst_Publication"),
        ("xpath", "//table[contains(@id, 'Publication')]", "XPath any Publication table"),
        ("xpath", "//table[contains(@id, 'dlst')]", "XPath any dlst table"),
        
        # CSS selectors
        ("css", "#ctl00_Body_ctl00_Table_Publication", "CSS Table_Publication"),
        ("css", "#ctl00_Body_ctl00_dlst_Publication", "CSS dlst_Publication"),
        ("css", "[id*='Publication']", "CSS any Publication element"),
        ("css", "[id*='dlst']", "CSS any dlst element"),
        
        # ID selectors (direct)
        ("id", "ctl00_Body_ctl00_Table_Publication", "ID Table_Publication"),
        ("id", "ctl00_Body_ctl00_dlst_Publication", "ID dlst_Publication")
    ]
    
    # Cell extraction selectors (to be used within found tables)
    cell_selectors = [
        ("css", "tbody tr td", "CSS tbody cells"),
        ("css", "tr td", "CSS direct row cells"),
        ("css", "td", "CSS all cells"),
        ("xpath", ".//tbody//tr//td", "XPath tbody cells"),
        ("xpath", ".//tr//td", "XPath all row cells"),
        ("xpath", ".//td", "XPath all cells")
    ]
    
    # Try each table selector method
    for method, selector, description in table_selectors:
        try:
            print(f"🔍 Trying {description}...")
            
            if method == "xpath":
                table_elements = driver.find_elements(By.XPATH, selector)
            elif method == "css":
                table_elements = driver.find_elements(By.CSS_SELECTOR, selector)
            elif method == "id":
                try:
                    table_element = driver.find_element(By.ID, selector)
                    table_elements = [table_element] if table_element else []
                except NoSuchElementException:
                    table_elements = []
            
            if table_elements:
                print(f"✅ Found {len(table_elements)} table(s) using {description}!")
                
                # For each found table, try to extract cells using different methods
                for table_idx, table in enumerate(table_elements):
                    print(f"  🔍 Analyzing table {table_idx + 1}...")
                    
                    # Try different cell extraction methods
                    for cell_method, cell_selector, cell_desc in cell_selectors:
                        try:
                            if cell_method == "xpath":
                                cells = table.find_elements(By.XPATH, cell_selector)
                            else:
                                cells = table.find_elements(By.CSS_SELECTOR, cell_selector)
                            
                            if cells:
                                print(f"    ✅ Found {len(cells)} cells using {cell_desc} in table {table_idx + 1}")
                                return cells
                        except Exception as e:
                            print(f"    ⚠️ {cell_desc} failed: {e}")
                            continue
                    
                    # If no cells found, try to find clickable elements within the table
                    try:
                        clickable_selectors = [
                            ("css", "a, button, [onclick], tr[onclick], td[onclick]", "CSS clickable elements"),
                            ("xpath", ".//a | .//button | .//*[@onclick] | .//tr[@onclick] | .//td[@onclick]", "XPath clickable elements")
                        ]
                        
                        for click_method, click_selector, click_desc in clickable_selectors:
                            try:
                                if click_method == "xpath":
                                    clickable = table.find_elements(By.XPATH, click_selector)
                                else:
                                    clickable = table.find_elements(By.CSS_SELECTOR, click_selector)
                                
                                if clickable:
                                    print(f"    ✅ Found {len(clickable)} clickable elements using {click_desc} in table {table_idx + 1}")
                                    return clickable
                            except Exception as e:
                                print(f"    ⚠️ {click_desc} failed: {e}")
                                continue
                    except Exception as e:
                        print(f"    ⚠️ Error finding clickable elements: {e}")
                    
                    # If no clickable elements, return table rows
                    try:
                        row_selectors = [
                            ("css", "tr", "CSS table rows"),
                            ("xpath", ".//tr", "XPath table rows"),
                            ("tag", "tr", "TAG table rows")
                        ]
                        
                        for row_method, row_selector, row_desc in row_selectors:
                            try:
                                if row_method == "xpath":
                                    rows = table.find_elements(By.XPATH, row_selector)
                                elif row_method == "tag":
                                    rows = table.find_elements(By.TAG_NAME, row_selector)
                                else:
                                    rows = table.find_elements(By.CSS_SELECTOR, row_selector)
                                
                                if rows:
                                    print(f"    ✅ Found {len(rows)} rows using {row_desc} in table {table_idx + 1}")
                                    return rows
                            except Exception as e:
                                print(f"    ⚠️ {row_desc} failed: {e}")
                                continue
                    except Exception as e:
                        print(f"    ⚠️ Error finding table rows: {e}")
        
        except Exception as e:
            print(f"⚠️ {description} failed: {e}")
            continue
    
    # JavaScript Path execution for direct cell targeting
    js_paths = [
        'document.querySelectorAll("#ctl00_Body_ctl00_Table_Publication > tbody > tr > td")',
        'document.querySelectorAll("#ctl00_Body_ctl00_dlst_Publication > tbody > tr > td")',
        'document.querySelectorAll("#ctl00_Body_ctl00_Table_Publication > tr > td")',
        'document.querySelectorAll("#ctl00_Body_ctl00_dlst_Publication > tr > td")'
    ]
    
    for js_path in js_paths:
        try:
            print(f"🔍 Trying JavaScript path: {js_path}")
            # Execute JavaScript to find elements
            cells = driver.execute_script(f"return Array.from({js_path});")
            if cells:
                print(f"✅ Found {len(cells)} cells using JavaScript path!")
                return cells
        except Exception as e:
            print(f"⚠️ JavaScript path failed: {e}")
    
    # Fallback to other selectors using multiple methods
    fallback_selectors = [
        # CSS fallbacks
        ("css", ".ad-row", "CSS ad-row"),
        ("css", ".advertisement-card", "CSS advertisement-card"),
        ("css", ".ad-item", "CSS ad-item"),
        ("css", ".job-listing", "CSS job-listing"),
        ("css", ".listing-row", "CSS listing-row"),
        ("css", "[class*='ad']", "CSS any ad class"),
        ("css", "[class*='listing']", "CSS any listing class"),
        ("css", "[class*='job']", "CSS any job class"),
        ("css", "tr[class*='row']", "CSS table rows with row class"),
        ("css", "div[class*='card']", "CSS card divs"),
        ("css", "tbody tr", "CSS tbody rows"),
        ("css", ".tbody", "CSS tbody class"),
        ("css", "[class='tbody']", "CSS tbody exact class"),
        ("css", "tbody[class='tbody']", "CSS tbody element with class"),
        
        # XPath fallbacks
        ("xpath", "//*[contains(@class, 'ad-row')]", "XPath ad-row class"),
        ("xpath", "//*[contains(@class, 'advertisement')]", "XPath advertisement class"),
        ("xpath", "//*[contains(@class, 'listing')]", "XPath listing class"),
        ("xpath", "//*[contains(@class, 'job')]", "XPath job class"),
        ("xpath", "//tr[contains(@class, 'row')]", "XPath table rows"),
        ("xpath", "//tbody//tr", "XPath tbody rows"),
        ("xpath", "//*[@class='tbody']", "XPath tbody class")
    ]
    
    for method, selector, description in fallback_selectors:
        try:
            print(f"🔍 Trying fallback {description}...")
            
            if method == "xpath":
                elements = driver.find_elements(By.XPATH, selector)
            else:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
            
            if elements:
                print(f"✅ Found {len(elements)} elements using fallback {description}")
                return elements
        except Exception as e:
            print(f"⚠️ Fallback {description} failed: {e}")
            continue
    
    # Last resort: find any clickable elements using multiple methods
    clickable_fallbacks = [
        ("css", "a, button, [onclick], [class*='click']", "CSS any clickable"),
        ("xpath", "//a | //button | //*[@onclick] | //*[contains(@class, 'click')]", "XPath any clickable")
    ]
    
    for method, selector, description in clickable_fallbacks:
        try:
            print(f"🔍 Trying {description} as last resort...")
            
            if method == "xpath":
                elements = driver.find_elements(By.XPATH, selector)
            else:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
            
            if elements:
                print(f"✅ Found {len(elements)} clickable elements using {description}")
                return elements
        except Exception as e:
            print(f"❌ Last resort {description} failed: {e}")
    
    print("❌ No advertisement elements found with any method")
    return []

def extract_publication_table_data(table_element):
    """Extract data from the publication table with ID ctl00_Body_ctl00_dlst_Publication."""
    print("🔍 Extracting data from publication table...")
    
    # Try different strategies to extract data from the table
    extracted_data = {}
    
    # Strategy 1: Look for standard table rows with td elements
    try:
        rows = table_element.find_elements(By.TAG_NAME, "tr")
        print(f"Found {len(rows)} rows in publication table")
        
        for i, row in enumerate(rows):
            tds = row.find_elements(By.TAG_NAME, "td")
            if len(tds) >= 2:
                key = tds[0].text.strip().replace(":", "")
                value = tds[1].text.strip()
                if key and value:
                    extracted_data[key] = value
                    print(f"  Row {i+1}: {key} = {value}")
            elif len(tds) == 1:
                # Single cell - might be a header or description
                cell_text = tds[0].text.strip()
                if cell_text:
                    extracted_data[f"info_{i+1}"] = cell_text
                    print(f"  Row {i+1}: Single cell = {cell_text}")
    except Exception as e:
        print(f"⚠️ Error extracting from table rows: {e}")
    
    # Strategy 2: Look for nested elements within the table
    try:
        # Look for divs, spans, or other elements that might contain data
        nested_elements = table_element.find_elements(By.CSS_SELECTOR, "div, span, p")
        for i, element in enumerate(nested_elements):
            text = element.text.strip()
            if text and len(text) > 3:  # Skip very short texts
                extracted_data[f"nested_{i+1}"] = text
                print(f"  Nested element {i+1}: {text[:50]}...")
    except Exception as e:
        print(f"⚠️ Error extracting nested elements: {e}")
    
    # Strategy 3: Get all text from the table as fallback
    if not extracted_data:
        try:
            all_text = table_element.text.strip()
            if all_text:
                extracted_data["full_content"] = all_text
                print(f"  Fallback: Extracted full table text ({len(all_text)} chars)")
        except Exception as e:
            print(f"⚠️ Error extracting full table text: {e}")
    
    return extracted_data

# Debug function to analyze page structure
def debug_page_structure(driver):
    """Debug function to analyze page structure using multiple detection methods."""
    print("\n🔍 DEBUGGING PAGE STRUCTURE:")
    print("=" * 50)
    
    # Check current URL
    current_url = driver.current_url
    print(f"Current URL: {current_url}")
    
    # Check page title
    page_title = driver.title
    print(f"Page title: {page_title}")
    
    # Check if we're still on login page
    page_source_lower = driver.page_source.lower()
    if "logga in" in page_source_lower or "login" in page_source_lower:
        print("❌ Still on login page!")
    elif "loggats ut" in page_source_lower:
        print("❌ User has been logged out!")
    
    # Check for tables using multiple methods
    tables = driver.find_elements(By.TAG_NAME, "table")
    print(f"Found {len(tables)} table elements")
    
    # List all table IDs
    if tables:
        print("Table IDs found:")
        for i, table in enumerate(tables):
            table_id = table.get_attribute("id")
            table_class = table.get_attribute("class")
            print(f"  Table {i+1}: id='{table_id}', class='{table_class}'")
    
    # Check specifically for publication tables using multiple methods
    table_detection_methods = [
        ("css", "#ctl00_Body_ctl00_dlst_Publication", "CSS dlst_Publication"),
        ("css", "#ctl00_Body_ctl00_Table_Publication", "CSS Table_Publication"),
        ("xpath", "//table[@id='ctl00_Body_ctl00_dlst_Publication']", "XPath dlst_Publication"),
        ("xpath", "//table[@id='ctl00_Body_ctl00_Table_Publication']", "XPath Table_Publication"),
        ("xpath", "//table[contains(@id, 'Publication')]", "XPath any Publication table"),
        ("xpath", "//table[contains(@id, 'dlst')]", "XPath any dlst table"),
        ("id", "ctl00_Body_ctl00_dlst_Publication", "ID dlst_Publication"),
        ("id", "ctl00_Body_ctl00_Table_Publication", "ID Table_Publication")
    ]
    
    found_tables = []
    
    for method, selector, description in table_detection_methods:
        try:
            if method == "xpath":
                elements = driver.find_elements(By.XPATH, selector)
            elif method == "css":
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
            elif method == "id":
                try:
                    element = driver.find_element(By.ID, selector)
                    elements = [element] if element else []
                except NoSuchElementException:
                    elements = []
            
            if elements:
                print(f"✅ Found {len(elements)} table(s) using {description}!")
                for i, table in enumerate(elements):
                    table_id = table.get_attribute("id")
                    outer_html = table.get_attribute("outerHTML")
                    print(f"   Table {i+1} ID: {table_id}")
                    print(f"   Table {i+1} HTML: {outer_html[:200]}...")
                    
                    # Test cell extraction methods on this table
                    cell_methods = [
                        ("css", "tbody tr td", "CSS tbody cells"),
                        ("css", "tr td", "CSS direct cells"),
                        ("xpath", ".//tbody//tr//td", "XPath tbody cells"),
                        ("xpath", ".//tr//td", "XPath direct cells"),
                        ("tag", "td", "TAG cells")
                    ]
                    
                    for cell_method, cell_selector, cell_desc in cell_methods:
                        try:
                            if cell_method == "xpath":
                                cells = table.find_elements(By.XPATH, cell_selector)
                            elif cell_method == "tag":
                                cells = table.find_elements(By.TAG_NAME, cell_selector)
                            else:
                                cells = table.find_elements(By.CSS_SELECTOR, cell_selector)
                            
                            if cells:
                                print(f"     ✅ {len(cells)} cells found using {cell_desc}")
                            else:
                                print(f"     ❌ No cells found using {cell_desc}")
                        except Exception as e:
                            print(f"     ⚠️ {cell_desc} failed: {e}")
                
                found_tables.extend(elements)
            else:
                print(f"❌ No tables found using {description}")
        except Exception as e:
            print(f"❌ Error with {description}: {e}")
    
    # Test direct JavaScript paths
    js_paths = [
        'document.querySelectorAll("#ctl00_Body_ctl00_Table_Publication > tbody > tr > td")',
        'document.querySelectorAll("#ctl00_Body_ctl00_dlst_Publication > tbody > tr > td")',
        'document.querySelectorAll("#ctl00_Body_ctl00_Table_Publication > tr > td")',
        'document.querySelectorAll("#ctl00_Body_ctl00_dlst_Publication > tr > td")'
    ]
    
    for js_path in js_paths:
        try:
            cells = driver.execute_script(f"return Array.from({js_path});")
            if cells:
                print(f"✅ Found {len(cells)} cells using JavaScript path: {js_path}")
            else:
                print(f"❌ No cells found using JavaScript path: {js_path}")
        except Exception as e:
            print(f"⚠️ JavaScript path failed {js_path}: {e}")
    
    # Check for common div structures
    divs_with_classes = driver.find_elements(By.CSS_SELECTOR, "div[class]")
    print(f"Found {len(divs_with_classes)} div elements with classes")
    
    # Print some class names for reference
    class_names = set()
    for div in divs_with_classes[:20]:  # Limit to first 20
        classes = div.get_attribute("class")
        if classes:
            class_names.update(classes.split())
    
    print("Common class names found:")
    for class_name in sorted(class_names)[:10]:  # Show first 10
        print(f"  - {class_name}")
    
    # Check for clickable elements
    clickable = driver.find_elements(By.CSS_SELECTOR, "a, button, [onclick]")
    print(f"Found {len(clickable)} clickable elements")
    
    if not found_tables:
        # Look for similar IDs using multiple methods
        similarity_selectors = [
            ("css", "[id*='dlst']", "CSS partial dlst"),
            ("css", "[id*='Publication']", "CSS partial Publication"),
            ("css", "[id*='Table']", "CSS partial Table"),
            ("css", "[id*='Body']", "CSS partial Body"),
            ("xpath", "//*[contains(@id, 'dlst')]", "XPath partial dlst"),
            ("xpath", "//*[contains(@id, 'Publication')]", "XPath partial Publication"),
            ("xpath", "//*[contains(@id, 'Table')]", "XPath partial Table"),
            ("xpath", "//*[contains(@id, 'Body')]", "XPath partial Body")
        ]
        
        print("Searching for elements with similar IDs:")
        for method, selector, description in similarity_selectors:
            try:
                if method == "xpath":
                    similar_elements = driver.find_elements(By.XPATH, selector)
                else:
                    similar_elements = driver.find_elements(By.CSS_SELECTOR, selector)
                
                if similar_elements:
                    print(f"Found {len(similar_elements)} elements using {description}:")
                    for elem in similar_elements[:5]:
                        elem_id = elem.get_attribute("id")
                        elem_tag = elem.tag_name
                        print(f"  - {elem_tag} with id='{elem_id}'")
            except Exception as e:
                print(f"Error with {description}: {e}")
    
    print("=" * 50)
    print("If you're still having issues, please ensure you're logged in and on the advertisements page.")
    
    return {
        "url": current_url,
        "title": page_title,
        "tables": len(tables),
        "divs_with_classes": len(divs_with_classes),
        "clickable_elements": len(clickable),
        "class_names": list(class_names)
    }

def check_and_navigate_to_ads_page(driver):
    """Help user navigate to the correct advertisements page."""
    print("\n🧭 NAVIGATION HELPER:")
    print("=" * 50)
    
    current_url = driver.current_url
    print(f"Current URL: {current_url}")
    
    # Look for navigation links
    nav_links = driver.find_elements(By.CSS_SELECTOR, "a[href*='annons'], a[href*='advertisement'], a[href*='publication']")
    if nav_links:
        print("Found potential advertisement navigation links:")
        for i, link in enumerate(nav_links[:3]):  # Show first 3
            link_text = link.text.strip()
            link_href = link.get_attribute("href")
            print(f"  {i+1}. '{link_text}' -> {link_href}")
    
    # Look for menu items
    menu_items = driver.find_elements(By.CSS_SELECTOR, "[class*='menu'] a, [class*='nav'] a")
    relevant_menus = []
    for item in menu_items:
        text = item.text.lower()
        if any(word in text for word in ['annons', 'advertisement', 'publication', 'upphandling']):
            relevant_menus.append(item)
    
    if relevant_menus:
        print("Found potential menu items:")
        for i, item in enumerate(relevant_menus[:3]):
            item_text = item.text.strip()
            item_href = item.get_attribute("href")
            print(f"  {i+1}. '{item_text}' -> {item_href}")
    
    print("=" * 50)
    print("Please navigate to the advertisements/publications page manually and then continue.")

# Wait for ads to load with multiple strategies
ad_elements = find_ad_elements(driver)

# If no elements found, run debug analysis
if not ad_elements:
    debug_info = debug_page_structure(driver)
    print("\n⚠️ No advertisement elements found. Running debug analysis...")
    
    # Run navigation helper
    check_and_navigate_to_ads_page(driver)
    
    # Ask user if they want to continue with manual selector
    user_input = input("\nWould you like to:\n1. Try again after navigation (r)\n2. Continue anyway (y)\n3. Exit and manually inspect (n)\nChoice (r/y/n): ")
    if user_input.lower() == 'r':
        # Try to find elements again
        ad_elements = find_ad_elements(driver)
        if not ad_elements:
            print("⚠️ Still no elements found. Please check page manually.")
    elif user_input.lower() != 'y':
        driver.quit()
        exit()

data_rows = []

# --- FILTER + EXTRACT ---
if not ad_elements:
    print("⚠️ No advertisement elements found. Please check the page structure.")
    driver.quit()
    exit()

for i, ad in enumerate(ad_elements):
    try:
        # Skip if element is not visible or interactable
        if not ad.is_displayed():
            continue
            
        ad_text = ad.text.lower()
        if not ad_text:  # Skip empty elements
            continue
            
        print(f"🔍 Processing ad {i+1}/{len(ad_elements)}: {ad_text[:60]}...")
        
        if any(keyword.lower() in ad_text for keyword in TARGET_KEYWORDS):
            print(f"✅ Found matching ad: {ad_text[:60]}...")

            # Check if this is a table row from the publication table (non-clickable)
            parent_table = None
            try:
                # Check if this element is within any publication table using multiple methods
                table_xpath_selectors = [
                    "./ancestor::table[@id='ctl00_Body_ctl00_dlst_Publication']",
                    "./ancestor::table[@id='ctl00_Body_ctl00_Table_Publication']",
                    "./ancestor::table[contains(@id, 'Publication')]",
                    "./ancestor::table[contains(@id, 'dlst')]"
                ]
                
                for xpath_selector in table_xpath_selectors:
                    try:
                        parent_table = ad.find_element(By.XPATH, xpath_selector)
                        if parent_table:
                            table_id = parent_table.get_attribute("id")
                            print(f"✅ This is a row from the publication table ({table_id}) - extracting data directly")
                            break
                    except NoSuchElementException:
                        continue
                
                if parent_table:
                    # Extract data directly from the row
                    row_data = {}
                    tds = ad.find_elements(By.TAG_NAME, "td")
                    if len(tds) >= 2:
                        key = tds[0].text.strip().replace(":", "")
                        value = tds[1].text.strip()
                        if key and value:
                            row_data[key] = value
                    elif len(tds) == 1:
                        row_data["content"] = tds[0].text.strip()
                    else:
                        row_data["full_row"] = ad.text.strip()
                    
                    if row_data:
                        data_rows.append(row_data)
                        print(f"✅ Extracted data directly from table row")
                    continue
            except Exception as e:
                print(f"⚠️ Error checking parent table: {e}")
                # Not in publication table, continue with normal click logic
                pass

            # Try to click the ad with multiple strategies (for clickable elements)
            try:
                # Scroll to element first
                driver.execute_script("arguments[0].scrollIntoView(true);", ad)
                time.sleep(1)
                
                # Try regular click
                ad.click()
            except ElementClickInterceptedException:
                # Try JavaScript click if regular click fails
                print("⚠️ Regular click failed, trying JavaScript click...")
                driver.execute_script("arguments[0].click();", ad)
            except Exception as click_error:
                print(f"❌ Could not click ad: {click_error}")
                # If clicking fails, try to extract data directly from the element
                try:
                    row_data = {"content": ad.text.strip()}
                    data_rows.append(row_data)
                    print("✅ Extracted data directly from non-clickable element")
                    continue
                except:
                    continue
            
            time.sleep(CLICK_DELAY)  # Give time for content to load

            # Try to find the specific publication table first using multiple methods
            tbody = None
            
            # Try multiple publication table selectors
            publication_table_selectors = [
                ("id", "ctl00_Body_ctl00_dlst_Publication", "ID dlst_Publication"),
                ("id", "ctl00_Body_ctl00_Table_Publication", "ID Table_Publication"),
                ("xpath", "//table[@id='ctl00_Body_ctl00_dlst_Publication']", "XPath dlst_Publication"),
                ("xpath", "//table[@id='ctl00_Body_ctl00_Table_Publication']", "XPath Table_Publication"),
                ("css", "#ctl00_Body_ctl00_dlst_Publication", "CSS dlst_Publication"),
                ("css", "#ctl00_Body_ctl00_Table_Publication", "CSS Table_Publication")
            ]
            
            for method, selector, description in publication_table_selectors:
                try:
                    if method == "id":
                        publication_table = WebDriverWait(driver, TBODY_WAIT_TIMEOUT).until(
                            EC.presence_of_element_located((By.ID, selector))
                        )
                    elif method == "xpath":
                        publication_table = WebDriverWait(driver, TBODY_WAIT_TIMEOUT).until(
                            EC.presence_of_element_located((By.XPATH, selector))
                        )
                    elif method == "css":
                        publication_table = WebDriverWait(driver, TBODY_WAIT_TIMEOUT).until(
                            EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                        )
                    
                    if publication_table:
                        print(f"✅ Found publication table using {description}!")
                        tbody = publication_table
                        break
                except TimeoutException:
                    continue
            
            if not tbody:
                print("⚠️ No publication table found, trying other tbody selectors...")
                
                # Try to find tbody with multiple strategies
                tbody_selectors = [
                    ("xpath", "//tbody", "XPath tbody"),
                    ("xpath", "//table//tbody", "XPath table tbody"),
                    ("xpath", "//div[@class='details']//tbody", "XPath details tbody"),
                    ("xpath", "//div[contains(@class, 'detail')]//tbody", "XPath detail tbody"),
                    ("xpath", "//div[contains(@class, 'info')]//tbody", "XPath info tbody"),
                    ("xpath", "//*[@class='tbody']", "XPath tbody class"),
                    ("css", "tbody", "CSS tbody"),
                    ("css", "table tbody", "CSS table tbody"),
                    ("css", ".tbody", "CSS tbody class")
                ]
                
                for method, selector, description in tbody_selectors:
                    try:
                        if method == "xpath":
                            tbody = WebDriverWait(driver, TBODY_WAIT_TIMEOUT).until(
                                EC.presence_of_element_located((By.XPATH, selector))
                            )
                        else:
                            tbody = WebDriverWait(driver, TBODY_WAIT_TIMEOUT).until(
                                EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                            )
                        
                        if tbody:
                            print(f"✅ Found tbody using {description}")
                            break
                    except TimeoutException:
                        continue
            
            if not tbody:
                print("⚠️ No tbody found, trying alternative data extraction...")
                # Try to find any table or structured data
                try:
                    # Look for any table elements
                    table = driver.find_element(By.TAG_NAME, "table")
                    tbody = table
                except NoSuchElementException:
                    # Look for div with structured data
                    try:
                        structured_data = driver.find_element(By.CSS_SELECTOR, "div[class*='detail'], div[class*='info']")
                        # Extract text data differently
                        row_data = {"content": structured_data.text}
                        data_rows.append(row_data)
                        print("✅ Extracted unstructured data")
                        continue
                    except NoSuchElementException:
                        print("❌ No structured data found")
                        continue

            if tbody:
                # Check if it's the publication table
                table_id = tbody.get_attribute("id")
                if table_id == "ctl00_Body_ctl00_dlst_Publication":
                    print("✅ Processing publication table data...")
                    row_data = extract_publication_table_data(tbody)
                else:
                    print("✅ Processing standard table data...")
                    rows = tbody.find_elements(By.TAG_NAME, "tr")
                    row_data = {}

                    for row in rows:
                        tds = row.find_elements(By.TAG_NAME, "td")
                        if len(tds) >= 2:
                            key = tds[0].text.strip().replace(":", "")
                            value = tds[1].text.strip()
                            if key and value:  # Only add non-empty data
                                row_data[key] = value

                if row_data:  # Only add if we found data
                    data_rows.append(row_data)
                    print(f"✅ Extracted {len(row_data)} data fields")
                else:
                    print("⚠️ No data extracted from tbody")
            
            # Try to go back or close modal if needed
            try:
                # Try common ways to go back
                driver.back()
                time.sleep(1)
            except:
                pass
                
        else:
            print(f"⏩ Skipped ad: {ad_text[:50]}...")
            
    except TimeoutException as e:
        print(f"⏰ Timeout while processing ad {i+1}: {e}")
        continue
    except Exception as e:
        print(f"❌ Error while processing ad {i+1}: {e}")
        continue

# --- SAVE TO CSV ---
if data_rows:
    df = pd.DataFrame(data_rows)
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
    print(f"✅ Extracted and saved {len(data_rows)} matching ads to '{OUTPUT_FILE}'")
else:
    print("⚠️ No matching ads found.")

driver.quit()
