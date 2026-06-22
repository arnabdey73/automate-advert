import csv
import pandas as pd
import os
import sys
import glob

def show_help():
    """Show usage instructions."""
    print("📚 Excel Data Extraction Tool")
    print("=" * 50)
    print("Usage:")
    print("  python extract_csv.py [input_file.xlsx] [--help] [--column COLUMN] [--mode MODE] [--row ROW]")
    print("")
    print("Options:")
    print("  input_file.xlsx    Excel file to process (optional)")
    print("  --help, -h         Show this help message")
    print("  --column COL       Column name or number to process")
    print("  --mode MODE        Processing mode: 'column' or 'cell' (default: column)")
    print("  --row ROW          Row number for cell mode (1-based)")
    print("")
    print("Examples:")
    print("  python extract_csv.py                              # Interactive mode")
    print("  python extract_csv.py data.xlsx                    # Interactive with specific file")
    print("  python extract_csv.py data.xlsx --column Details   # Auto-process Details column")
    print("  python extract_csv.py data.xlsx --column 2 --mode cell --row 3  # Process specific cell")
    print("")
    print("Features:")
    print("  ✅ Auto-detects Excel files in directory")
    print("  ✅ Interactive column selection")
    print("  ✅ Process entire column or specific cell")
    print("  ✅ Row preview and selection")
    print("  ✅ Smart output naming")
    print("  ✅ Supports .xlsx and .xls files")
    print("  ✅ CSV fallback if Excel writing fails")
    print("  ✅ Non-interactive mode with command-line args")

def parse_command_line_args():
    """Parse command line arguments."""
    args = {
        'input_file': None,
        'column': None,
        'mode': 'column',
        'row': 1
    }
    
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        
        if arg in ['--help', '-h', 'help']:
            show_help()
            exit(0)
        elif arg == '--column':
            if i + 1 < len(sys.argv):
                args['column'] = sys.argv[i + 1]
                i += 2
            else:
                print("❌ Error: --column requires a value")
                exit(1)
        elif arg == '--mode':
            if i + 1 < len(sys.argv):
                mode = sys.argv[i + 1].lower()
                if mode in ['column', 'cell']:
                    args['mode'] = mode
                    i += 2
                else:
                    print("❌ Error: --mode must be 'column' or 'cell'")
                    exit(1)
            else:
                print("❌ Error: --mode requires a value")
                exit(1)
        elif arg == '--row':
            if i + 1 < len(sys.argv):
                try:
                    args['row'] = int(sys.argv[i + 1])
                    i += 2
                except ValueError:
                    print("❌ Error: --row must be a number")
                    exit(1)
            else:
                print("❌ Error: --row requires a value")
                exit(1)
        elif not arg.startswith('--'):
            if args['input_file'] is None:
                args['input_file'] = arg
            i += 1
        else:
            print(f"❌ Error: Unknown argument '{arg}'")
            exit(1)
    
    return args

# Parse command line arguments
cmd_args = parse_command_line_args()

def find_input_file():
    """Find Excel input file using command line argument or auto-detection."""
    
    # Check if file specified in command line args
    if cmd_args['input_file']:
        input_file = cmd_args['input_file']
        if os.path.exists(input_file):
            print(f"📁 Using file from command line: {input_file}")
            return input_file
        else:
            print(f"❌ Error: File '{input_file}' not found!")
            exit(1)
    
    # Method 1: Look for default input.xlsx
    if os.path.exists("input.xlsx"):
        print("📁 Using default file: input.xlsx")
        return "input.xlsx"
    
    # Method 2: Auto-detect Excel files in directory
    excel_files = glob.glob("*.xlsx") + glob.glob("*.xls")
    if excel_files:
        if len(excel_files) == 1:
            print(f"📁 Auto-detected Excel file: {excel_files[0]}")
            return excel_files[0]
        else:
            print("📁 Multiple Excel files found:")
            for i, file in enumerate(excel_files, 1):
                print(f"  {i}. {file}")
            
            while True:
                try:
                    choice = input("\n🔢 Enter file number (or 'q' to quit): ").strip()
                    if choice.lower() == 'q':
                        exit(0)
                    choice_idx = int(choice) - 1
                    if 0 <= choice_idx < len(excel_files):
                        selected_file = excel_files[choice_idx]
                        print(f"� Selected: {selected_file}")
                        return selected_file
                    else:
                        print("❌ Invalid number. Please try again.")
                except (EOFError, KeyboardInterrupt):
                    # Auto-select first file if no input available
                    selected_file = excel_files[0]
                    print(f"🎯 Auto-selecting first file: {selected_file} (no input available)")
                    return selected_file
                except ValueError:
                    print("❌ Please enter a valid number or 'q' to quit.")
    
    # Method 3: No Excel files found
    print("❌ No Excel files found!")
    print("💡 Options:")
    print("   1. Place an Excel file (.xlsx or .xls) in this directory")
    print("   2. Run with file path: python extract_csv.py 'path/to/your/file.xlsx'")
    print("   3. Name your file 'input.xlsx' for automatic detection")
    exit(1)

# Find the input file
input_file = find_input_file()

try:
    # Load the Excel file
    print(f"📖 Loading {input_file}...")
    df = pd.read_excel(input_file)
    # Convert DataFrame to list of dictionaries for easier processing
    rows = df.to_dict('records')
    print(f"✅ Loaded {len(rows)} rows from Excel file")
    
    # Display available columns
    print(f"📋 Available columns: {list(df.columns)}")
    
except Exception as e:
    print(f"❌ Error reading Excel file: {e}")
    print("💡 Make sure the file is a valid Excel (.xlsx) file and not corrupted")
    exit(1)

def select_target_column(columns):
    """Allow user to select target column interactively."""
    
    # Default column names to try first
    default_candidates = ["Details", "Data", "Content", "Description", "Text", "Info"]
    
    # Check if any default candidates exist
    for candidate in default_candidates:
        if candidate in columns:
            try:
                use_default = input(f"🎯 Found column '{candidate}'. Use this column? (y/n): ").strip().lower()
                if use_default in ['y', 'yes', '']:
                    return candidate
            except (EOFError, KeyboardInterrupt):
                print(f"🎯 Auto-selecting column '{candidate}' (no input available)")
                return candidate
    
    # Let user choose from available columns
    print("\n📋 Available columns:")
    for i, col in enumerate(columns, 1):
        print(f"  {i}. {col}")
    
    while True:
        try:
            choice = input(f"\n🔢 Enter column number (1-{len(columns)}): ").strip()
            choice_idx = int(choice) - 1
            if 0 <= choice_idx < len(columns):
                selected_column = columns[choice_idx]
                print(f"🎯 Selected column: '{selected_column}'")
                return selected_column
            else:
                print(f"❌ Invalid number. Please enter 1-{len(columns)}.")
        except (EOFError, KeyboardInterrupt):
            # Auto-select first column if no input available
            selected_column = columns[0]
            print(f"🎯 Auto-selecting first column: '{selected_column}' (no input available)")
            return selected_column
        except ValueError:
            print("❌ Please enter a valid number.")

def select_processing_mode(total_rows):
    """Allow user to choose between processing entire column or specific cell."""
    print("\n📋 Processing Options:")
    print("  1. Process entire column (all rows)")
    print("  2. Process specific cell (single row)")
    
    while True:
        try:
            choice = input("\n🔢 Enter processing mode (1 or 2): ").strip()
            if choice == '1':
                return 'column', None
            elif choice == '2':
                return 'cell', select_target_row(total_rows)
            else:
                print("❌ Invalid choice. Please enter 1 or 2.")
        except (EOFError, KeyboardInterrupt):
            print("🎯 Auto-selecting column processing mode (no input available)")
            return 'column', None
        except ValueError:
            print("❌ Please enter 1 or 2.")

def select_target_row(total_rows):
    """Allow user to select target row interactively."""
    print(f"\n📋 Available rows: 1 to {total_rows}")
    
    # Show preview of first few rows
    print("\n🔍 Preview of first 5 rows:")
    preview_rows = min(5, total_rows)
    for i in range(preview_rows):
        row_data = rows[i]
        print(f"  Row {i+1}: {str(row_data)[:100]}..." if len(str(row_data)) > 100 else f"  Row {i+1}: {row_data}")
    
    if total_rows > 5:
        print(f"  ... and {total_rows - 5} more rows")
    
    while True:
        try:
            choice = input(f"\n🔢 Enter row number (1-{total_rows}): ").strip()
            row_idx = int(choice) - 1
            if 0 <= row_idx < total_rows:
                print(f"🎯 Selected row: {choice}")
                return row_idx
            else:
                print(f"❌ Invalid number. Please enter 1-{total_rows}.")
        except (EOFError, KeyboardInterrupt):
            # Auto-select first row if no input available
            print("🎯 Auto-selecting row 1 (no input available)")
            return 0
        except ValueError:
            print("❌ Please enter a valid number.")

def process_cell_data(cell_content, source_row):
    """
    Enhanced cell data processing with multiple parsing strategies.
    Returns structured data list with proper formatting.
    """
    structured_data = []
    
    print(f"\n🔍 Analyzing cell data structure...")
    print(f"📄 Raw content preview: {cell_content[:200]}...")
    
    # Strategy 1: Key-value pairs with different separators
    strategies = [
        # Format: "Key: Value; Key2: Value2 | Key3: Value3"
        {
            'name': 'Colon-Semicolon-Pipe',
            'record_sep': ' | ',
            'field_sep': '; ',
            'kv_sep': ': '
        },
        # Format: "Key=Value,Key2=Value2|Key3=Value3"
        {
            'name': 'Equals-Comma-Pipe',
            'record_sep': '|',
            'field_sep': ',',
            'kv_sep': '='
        },
        # Format: "Key: Value\nKey2: Value2\n\nKey3: Value3"
        {
            'name': 'Colon-Newline',
            'record_sep': '\n\n',
            'field_sep': '\n',
            'kv_sep': ': '
        },
        # Format: "Key - Value; Key2 - Value2"
        {
            'name': 'Dash-Semicolon',
            'record_sep': None,
            'field_sep': '; ',
            'kv_sep': ' - '
        },
        # Format: "Key:Value\nKey2:Value2" (no spaces)
        {
            'name': 'Colon-No-Space',
            'record_sep': '\n',
            'field_sep': '\n',
            'kv_sep': ':'
        },
        # Format: "Key\tValue\nKey2\tValue2" (tab separated)
        {
            'name': 'Tab-Separated',
            'record_sep': '\n',
            'field_sep': '\n',
            'kv_sep': '\t'
        }
    ]
    
    print(f"🔍 Trying different parsing strategies for cell data...")
    
    for strategy in strategies:
        print(f"   📝 Testing strategy: {strategy['name']}")
        
        try:
            # Split into records
            if strategy['record_sep']:
                items = cell_content.split(strategy['record_sep'])
            else:
                items = [cell_content]
            
            temp_data = []
            for item_idx, item in enumerate(items):
                if not item.strip():
                    continue
                    
                # Split into fields
                fields = item.split(strategy['field_sep'])
                record = {}
                
                for field in fields:
                    field = field.strip()
                    if strategy['kv_sep'] in field:
                        parts = field.split(strategy['kv_sep'], 1)
                        if len(parts) == 2:
                            key, value = parts
                            key = key.strip()
                            value = value.strip()
                            
                            # Clean up key and value
                            key = clean_field_name(key)
                            value = clean_field_value(value)
                            
                            if key and value:
                                record[key] = value
                
                if record:
                    record['source_row'] = source_row
                    record['record_number'] = item_idx + 1
                    record['parsing_strategy'] = strategy['name']
                    temp_data.append(record)
            
            if temp_data:
                print(f"   ✅ Strategy '{strategy['name']}' found {len(temp_data)} records")
                print(f"   📊 Sample fields: {list(temp_data[0].keys())[:5]}...")
                structured_data.extend(temp_data)
                break
            else:
                print(f"   ❌ Strategy '{strategy['name']}' found no records")
                
        except Exception as e:
            print(f"   ❌ Strategy '{strategy['name']}' failed: {e}")
            continue
    
    # If no strategy worked, try intelligent text parsing
    if not structured_data:
        print("   🔄 Trying intelligent text parsing...")
        structured_data = intelligent_text_parsing(cell_content, source_row)
    
    # If still no data, create a fallback record
    if not structured_data:
        print("   🔄 Creating fallback structured record...")
        structured_data = create_fallback_record(cell_content, source_row)
    
    return structured_data

def clean_field_name(field_name):
    """Clean and standardize field names."""
    if not field_name:
        return ""
    
    # Remove common prefixes/suffixes
    field_name = field_name.strip()
    field_name = field_name.strip(':-_.,')
    
    # Convert to title case
    field_name = field_name.title()
    
    # Replace common separators with underscores
    field_name = field_name.replace(' ', '_').replace('-', '_').replace('.', '_')
    
    # Remove multiple underscores
    while '__' in field_name:
        field_name = field_name.replace('__', '_')
    
    return field_name.strip('_')

def clean_field_value(field_value):
    """Clean and standardize field values."""
    if not field_value:
        return ""
    
    # Remove extra whitespace
    field_value = field_value.strip()
    
    # Remove quotes if they wrap the entire value
    if (field_value.startswith('"') and field_value.endswith('"')) or \
       (field_value.startswith("'") and field_value.endswith("'")):
        field_value = field_value[1:-1]
    
    # Convert newlines to spaces
    field_value = field_value.replace('\n', ' ').replace('\r', ' ')
    
    # Remove multiple spaces
    while '  ' in field_value:
        field_value = field_value.replace('  ', ' ')
    
    return field_value.strip()

def parse_line_by_line(cell_content, source_row):
    """Fallback parsing strategy - line by line."""
    structured_data = []
    lines = cell_content.split('\n')
    
    record = {}
    for line in lines:
        line = line.strip()
        if not line:
            if record:
                record['source_row'] = source_row
                record['parsing_strategy'] = 'Line_By_Line'
                structured_data.append(record)
                record = {}
            continue
        
        # Look for key-value patterns
        for sep in [': ', '=', ' - ', ':\t', '\t']:
            if sep in line:
                parts = line.split(sep, 1)
                if len(parts) == 2:
                    key = clean_field_name(parts[0])
                    value = clean_field_value(parts[1])
                    if key and value:
                        record[key] = value
                break
        else:
            # If no separator found, treat as a general field
            if line:
                field_name = f"Field_{len(record) + 1}"
                record[field_name] = clean_field_value(line)
    
    # Add the last record if exists
    if record:
        record['source_row'] = source_row
        record['parsing_strategy'] = 'Line_By_Line'
        structured_data.append(record)
    
    return structured_data

def intelligent_text_parsing(cell_content, source_row):
    """Intelligent text parsing for unstructured data."""
    import re
    
    structured_data = []
    print("   🧠 Using intelligent text parsing...")
    
    # Try to find patterns in the text
    lines = cell_content.split('\n')
    
    # Pattern 1: Look for lines that contain potential key-value pairs
    kv_patterns = [
        r'([A-Za-z\s]+):\s*(.+)',  # "Name: John Doe"
        r'([A-Za-z\s]+)\s*-\s*(.+)',  # "Name - John Doe"
        r'([A-Za-z\s]+)\s*=\s*(.+)',  # "Name = John Doe"
        r'([A-Za-z\s]+)\s*\|\s*(.+)',  # "Name | John Doe"
    ]
    
    record = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Try each pattern
        for pattern in kv_patterns:
            match = re.match(pattern, line)
            if match:
                key = clean_field_name(match.group(1))
                value = clean_field_value(match.group(2))
                if key and value:
                    record[key] = value
                break
        else:
            # If no pattern matches, look for common data patterns
            if re.search(r'\b\d{4}-\d{2}-\d{2}\b', line):  # Date pattern
                record['Date'] = clean_field_value(line)
            elif re.search(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', line):  # Email pattern
                record['Email'] = clean_field_value(line)
            elif re.search(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', line):  # Phone pattern
                record['Phone'] = clean_field_value(line)
            elif len(line) > 10:  # Long text, might be description
                if 'Description' not in record:
                    record['Description'] = clean_field_value(line)
                else:
                    record['Additional_Info'] = clean_field_value(line)
            else:
                # Short text, might be a title or name
                field_name = f"Field_{len(record) + 1}"
                record[field_name] = clean_field_value(line)
    
    if record:
        record['source_row'] = source_row
        record['parsing_strategy'] = 'Intelligent_Text_Parsing'
        structured_data.append(record)
        print(f"   ✅ Intelligent parsing found {len(record)-2} fields")
    
    return structured_data

def create_fallback_record(cell_content, source_row):
    """Create a fallback structured record when parsing fails."""
    print("   📝 Creating fallback record with original content...")
    
    # Split content into manageable chunks
    lines = cell_content.split('\n')
    sentences = []
    
    for line in lines:
        line = line.strip()
        if line:
            # Split by common sentence endings
            import re
            parts = re.split(r'[.!?]+', line)
            for part in parts:
                part = part.strip()
                if part:
                    sentences.append(part)
    
    record = {
        'source_row': source_row,
        'parsing_strategy': 'Fallback_Record',
        'original_content': clean_field_value(cell_content),
        'content_length': len(cell_content),
        'line_count': len(lines)
    }
    
    # Add up to 5 content chunks
    for i, sentence in enumerate(sentences[:5]):
        field_name = f"Content_Part_{i+1}"
        record[field_name] = clean_field_value(sentence)
    
    print(f"   ✅ Created fallback record with {len(record)-3} content parts")
    return [record]

def create_formatted_excel(df, output_file, processing_mode, target_row=None):
    """Create a properly formatted Excel file with styling and metadata."""
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils.dataframe import dataframe_to_rows
    from datetime import datetime
    
    # Create workbook and worksheet
    wb = Workbook()
    ws = wb.active
    ws.title = "Extracted Data"
    
    # Add metadata sheet
    metadata_ws = wb.create_sheet("Metadata")
    metadata_ws.append(["Extraction Information"])
    metadata_ws.append(["Extraction Date", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
    metadata_ws.append(["Processing Mode", processing_mode])
    if target_row:
        metadata_ws.append(["Target Row", target_row])
    metadata_ws.append(["Total Records", len(df)])
    metadata_ws.append(["Columns", ", ".join(df.columns.tolist())])
    
    # Style the metadata sheet
    for row in metadata_ws.iter_rows(min_row=1, max_row=1, min_col=1, max_col=1):
        for cell in row:
            cell.font = Font(bold=True, size=14)
            cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
            cell.font = Font(bold=True, size=14, color="FFFFFF")
    
    # Add data to main sheet
    for r in dataframe_to_rows(df, index=False, header=True):
        ws.append(r)
    
    # Style the header row
    header_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
    header_font = Font(bold=True, size=12)
    header_alignment = Alignment(horizontal="center", vertical="center")
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = header_alignment
    
    # Auto-adjust column widths
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        
        adjusted_width = min(max_length + 2, 50)  # Cap at 50 characters
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Add borders to data cells
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    for row in ws.iter_rows(min_row=1, max_row=len(df) + 1):
        for cell in row:
            cell.border = thin_border
            if cell.row > 1:  # Data rows
                cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
    
    # Highlight parsing strategy column if it exists
    if 'parsing_strategy' in df.columns:
        strategy_col = df.columns.get_loc('parsing_strategy') + 1
        strategy_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
        
        for row in range(2, len(df) + 2):
            ws.cell(row=row, column=strategy_col).fill = strategy_fill
    
    # Save the workbook
    wb.save(output_file)
    print(f"📊 Created formatted Excel file with {len(df)} records and metadata sheet")

# Identify the column with unprocessed data
# Check if column is specified in command line arguments
if cmd_args['column']:
    # Handle both column name and column number
    if cmd_args['column'].isdigit():
        col_idx = int(cmd_args['column']) - 1
        if 0 <= col_idx < len(df.columns):
            target_column = df.columns[col_idx]
            print(f"🎯 Using column from command line (by number): '{target_column}'")
        else:
            print(f"❌ Error: Column number {cmd_args['column']} is invalid (available: 1-{len(df.columns)})")
            exit(1)
    else:
        # Column name specified
        if cmd_args['column'] in df.columns:
            target_column = cmd_args['column']
            print(f"🎯 Using column from command line: '{target_column}'")
        else:
            print(f"❌ Error: Column '{cmd_args['column']}' not found!")
            print(f"📋 Available columns: {list(df.columns)}")
            exit(1)
else:
    # Interactive mode
    target_column = select_target_column(list(df.columns))

# Select processing mode (entire column or specific cell)
# Check if mode is specified in command line arguments
if cmd_args['mode'] and cmd_args['mode'] in ['column', 'cell']:
    if cmd_args['mode'] == 'column':
        processing_mode = 'column'
        target_row = None
        print(f"🎯 Using processing mode from command line: column")
    else:
        processing_mode = 'cell'
        # Check if row is specified
        if cmd_args['row']:
            target_row = cmd_args['row'] - 1  # Convert to 0-based index
            if 0 <= target_row < len(rows):
                print(f"🎯 Using processing mode from command line: cell at row {cmd_args['row']}")
            else:
                print(f"❌ Error: Row number {cmd_args['row']} is invalid (available: 1-{len(rows)})")
                exit(1)
        else:
            print("❌ Error: Cell mode requires --row argument")
            exit(1)
else:
    # Interactive mode
    processing_mode, target_row = select_processing_mode(len(rows))

structured_data = []

if processing_mode == 'column':
    print(f"🔍 Processing entire column: '{target_column}'...")
    
    for i, row in enumerate(rows):
        block = row.get(target_column)
        if not block or pd.isna(block):  # Handle NaN values from Excel
            continue

        # Convert to string if it's not already
        block = str(block)
        
        print(f"\n📄 Processing row {i+1}...")
        # Use enhanced processing for each cell
        cell_data = process_cell_data(block, i + 1)
        structured_data.extend(cell_data)
        
        # Show summary for this row
        if cell_data:
            print(f"  ✅ Extracted {len(cell_data)} records from row {i+1}")
            for j, record in enumerate(cell_data):
                key_count = len([k for k in record.keys() if k not in ['source_row', 'parsing_strategy', 'record_number']])
                print(f"    📋 Record {j+1}: {key_count} fields using {record.get('parsing_strategy', 'Unknown')}")
        else:
            print(f"  ⚠️ No data extracted from row {i+1}")
    
    # Show overall summary
    if structured_data:
        print(f"\n📊 Column Processing Summary:")
        print("=" * 50)
        strategies_used = {}
        for record in structured_data:
            strategy = record.get('parsing_strategy', 'Unknown')
            strategies_used[strategy] = strategies_used.get(strategy, 0) + 1
        
        for strategy, count in strategies_used.items():
            print(f"  🔹 {strategy}: {count} records")
        print("=" * 50)

elif processing_mode == 'cell':
    print(f"🔍 Processing specific cell: '{target_column}' at row {target_row + 1}...")
    
    # Get the specific cell data
    row = rows[target_row]
    block = row.get(target_column)
    
    if not block or pd.isna(block):
        print("⚠️ Selected cell is empty or contains NaN value!")
    else:
        # Convert to string if it's not already
        block = str(block)
        
        print(f"📄 Cell content:\n{block}")
        print(f"📄 Cell content length: {len(block)} characters")
        
        # Enhanced processing with multiple parsing strategies
        structured_data = process_cell_data(block, target_row + 1)
        
        # Display parsed data in a pretty format
        print(f"\n📊 Parsed Data Summary:")
        print("=" * 50)
        for i, record in enumerate(structured_data):
            print(f"\n📋 Record {i+1}:")
            for key, value in record.items():
                if key not in ['source_row', 'parsing_strategy', 'record_number']:
                    print(f"  🔹 {key}: {value}")
            print(f"  📍 Strategy: {record.get('parsing_strategy', 'Unknown')}")
        print("=" * 50)

print(f"✅ Extracted {len(structured_data)} structured records from {len(rows)} total rows")

# Display final extraction summary
if structured_data:
    print(f"\n📊 Final Extraction Results:")
    print("=" * 60)
    
    # Show column information
    all_columns = set()
    for record in structured_data:
        all_columns.update(record.keys())
    
    data_columns = [col for col in all_columns if col not in ['source_row', 'parsing_strategy', 'record_number']]
    print(f"📋 Data Columns Found: {len(data_columns)}")
    for col in sorted(data_columns):
        count = sum(1 for record in structured_data if col in record and record[col])
        print(f"  🔹 {col}: {count} records")
    
    # Show sample records
    print(f"\n📝 Sample Records (first 3):")
    for i, record in enumerate(structured_data[:3]):
        print(f"\n  📋 Record {i+1} (Row {record.get('source_row', 'Unknown')}):")
        for key, value in record.items():
            if key not in ['source_row', 'parsing_strategy', 'record_number']:
                display_value = str(value)[:50] + "..." if len(str(value)) > 50 else str(value)
                print(f"    🔸 {key}: {display_value}")
    
    if len(structured_data) > 3:
        print(f"\n  ... and {len(structured_data) - 3} more records")
    
    print("=" * 60)

# Write structured data to new Excel file with enhanced formatting
if structured_data:
    try:
        output_df = pd.DataFrame(structured_data)
        
        # Generate output filename based on input filename and processing mode
        base_name = os.path.splitext(input_file)[0]  # Remove extension
        if processing_mode == 'cell':
            output_file = f"{base_name}_cell_row{target_row + 1}_extracted.xlsx"
        else:
            output_file = f"{base_name}_extracted.xlsx"
        
        # Enhanced Excel formatting
        create_formatted_excel(output_df, output_file, processing_mode, target_row if processing_mode == 'cell' else None)
        
        if processing_mode == 'cell':
            print(f"✅ Successfully processed cell '{target_column}' at row {target_row + 1} from {input_file}")
        else:
            print(f"✅ Successfully processed {len(rows)} rows from {input_file}")
        print(f"✅ Extracted {len(structured_data)} structured records to {output_file}")
        print(f"📊 Columns created: {list(output_df.columns)}")
        
    except Exception as e:
        print(f"❌ Error creating formatted Excel file: {e}")
        print("💡 Trying to save as basic Excel instead...")
        
        # Fallback to basic Excel
        try:
            output_df.to_excel(output_file, index=False)
            print(f"✅ Successfully saved as basic Excel: {output_file}")
        except Exception as e2:
            print(f"❌ Error writing basic Excel file: {e2}")
            print("💡 Trying to save as CSV instead...")
            
            # Fallback to CSV with same naming convention
            try:
                if processing_mode == 'cell':
                    csv_output = f"{base_name}_cell_row{target_row + 1}_extracted.csv"
                else:
                    csv_output = f"{base_name}_extracted.csv"
                output_df.to_csv(csv_output, index=False)
                print(f"✅ Successfully saved as {csv_output}")
            except Exception as e3:
                print(f"❌ Error writing CSV file: {e3}")
                
else:
    print("⚠️ No structured data was extracted!")
    print("💡 Check that:")
    print(f"   - Column '{target_column}' exists in your Excel file")
    if processing_mode == 'cell':
        print(f"   - Row {target_row + 1} contains valid data")
    print("   - The data follows the expected format: 'Key: Value; Key2: Value2 | ...'")
    print("   - The data is not empty or contains valid separators")
