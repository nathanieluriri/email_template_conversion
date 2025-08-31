Template Conversion & Cleanup Script
This Python script automates the process of converting placeholder formats in a large number of text-based files. It reads files from a source directory, replaces old [square_bracket] placeholders with new ${curly_brace} variables, and saves the modified files to a destination directory while preserving the original folder structure.

The script is designed to be robust, handling invalid or unmapped placeholders by removing them and generating a detailed audit log for review.

🚀 Key Features
Bulk File Processing: Recursively scans an entire directory (before) and processes every file within it.

Intelligent Placeholder Replacement: Replaces placeholders based on a central mapping file (square_to_curly.py).

Strict Formatting Rules: Only replaces a placeholder if its corresponding value in the map is in the correct ${...} format.

Automatic Cleanup: Removes any placeholders that are not defined in the mapping file or do not meet the formatting criteria.

Whitespace Tidying: Normalizes extra spaces and blank lines to keep the output files clean.

Preserves Directory Structure: The original folder hierarchy from the source directory is perfectly replicated in the destination (after) directory.

Audit Logging: Creates a detailed conversion_log.txt file that lists every placeholder that was removed and the file it was removed from.

📂 Required File Structure
For the script to work correctly, your project must be organized as follows:

your_project_folder/
│
├── before/                  # <-- Place all your original files and folders here
│   ├── email_template_1.html
│   └── subfolder/
│       └── another_document.txt
│
├── after/                   # <-- The script will create this folder for the results
│
├── square_to_curly.py       # <-- Your conversion rulebook (dictionary)
│
└── run_conversion.py        # <-- The main script you will run

🛠️ How to Use
Step 1: Configure Your Conversion Rules
Before running the script, you must define your placeholder translations in the square_to_curly.py file. This file should contain a single Python dictionary named square_to_curly.

Keys: The old placeholder in square brackets (e.g., "[client_name]").

Values: The new placeholder in curly braces (e.g., "${Clients.Name}").

Example square_to_curly.py:

# square_to_curly.py

square_to_curly = {
    # Valid Mappings (will be replaced)
    "[client_first_name]": "${Clients.FirstName}",
    "[client_last_name]": "${Clients.LastName}",
    "[report_date]": "${Reports.GeneratedDate}",

    # Invalid Mappings (will be REMOVED and logged)
    "[client_city]": "Clients.City",  # Invalid: Missing ${}
    "[client_state]": None,           # Invalid: No mapping provided
    # Any placeholder not in this dictionary will also be removed.
}

# Step 2: Place Your Source Files
# Move all the files and folders you want to convert into the before directory. (create files for everything you want to convert and put it in the before folder)

## Step 3: Run the Script
### Open a terminal or command prompt, navigate to your_project_folder, and execute the main script:

# python main.py

The script will print the progress for each file it processes.

Step 4: Review the Output
The converted files will be available in the 'after' folder, maintaining the original structure.

A new file, conversion_log.txt, will be created. Open this file to see a detailed report of all placeholders that were removed because they were not found in your mapping or had an invalid format. This is extremely useful for auditing the conversion.

⚙️ How It Works: A Look Inside the Code
The script is divided into several key components:

Configuration (run_conversion.py top lines): Sets the names for the source (before), destination (after), and log file (conversion_log.txt).

get_valid_replacement(match): This is the core logic for the replacement. For every [placeholder] found:

It looks up the placeholder in the square_to_curly dictionary.

It checks if the returned value exists AND starts with ${.

If the check passes, it returns the valid replacement.

If the check fails, it adds the original placeholder to a global unmapped list and returns an empty string, effectively deleting it.

transform_text(text): This function orchestrates the cleanup for the content of a single file. It uses the BRACKET_RE.sub() method with our custom get_valid_replacement logic to perform all the replacements at once. It also handles the cleanup of extra whitespace.

process_files(source_dir, dest_dir): This is the main project manager. It walks through the before directory, reads each file, passes its content to transform_text, and writes the modified content to the corresponding location in the after directory. It also collects all the unmapped placeholders from every file to generate the final log.

if __name__ == "__main__":: This standard Python block is the entry point that kicks off the entire process by calling process_files().