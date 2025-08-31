# run_conversion.py
import os
import re
from square_to_curly import square_to_curly

SOURCE_FOLDER = "before"
DEST_FOLDER = "after"
LOG_FILE = "conversion_log.txt"
unmapped = set()

# Place this new function above the 'transform_text' function
def get_valid_replacement(match):
    """Checks for a valid, correctly formatted replacement."""
    # Get the original token, e.g., "[client_name]"
    token = match.group(0)
    
    # Look up the potential replacement
    replacement = square_to_curly.get(token)
    
    # RULE CHECK: Is the replacement valid and does it have the "${...}" format?
    if replacement and replacement.startswith("${"):
        return replacement  # Yes, it's valid. Return it.
    
    # Otherwise, it's invalid. Add to unmapped and return ""
    unmapped.add(token)
    return ""


BRACKET_RE = re.compile(r"\[[^\[\]\n]*\]")  # match [anything] on a single line

def transform_text(text):
    global unmapped # Allow this function to access the 'unmapped' set
   

    # ORIGINAL LINE EDITED to use the new helper function
    out = BRACKET_RE.sub(get_valid_replacement, text)

    # ... the rest of your function remains the same ...
    out = re.sub(r"[ \t]{2,}", " ", out)
    out = re.sub(r"\n{3,}", "\n\n", out)

    return out, sorted(unmapped)

def process_files(source_dir, dest_dir):
    if not os.path.exists(source_dir):
        print(f"❌ Source folder '{source_dir}' not found.")
        return

    os.makedirs(dest_dir, exist_ok=True)
    removed_overall = {}

    for root, _, files in os.walk(source_dir):
        rel = os.path.relpath(root, source_dir)
        dest_root = os.path.join(dest_dir, rel)
        os.makedirs(dest_root, exist_ok=True)

        for file in files:
            src = os.path.join(root, file)
            dst = os.path.join(dest_root, file)

            try:
                with open(src, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()

                new_content, unmapped = transform_text(content)

                with open(dst, "w", encoding="utf-8") as f:
                    f.write(new_content)

                if unmapped:
                    removed_overall[src] = unmapped

                print(f"✅ Processed: {dst}")
            except Exception as e:
                print(f"⚠️ Could not process {src}: {e}")

    # Write audit log
    if removed_overall:
        with open(LOG_FILE, "w", encoding="utf-8") as log:
            for path, tokens in removed_overall.items():
                log.write(f"{path}\n")
                for t in tokens:
                    log.write(f"  - removed (no mapping): {t}\n")
                log.write("\n")
        print(f"📝 Wrote audit log of unmapped placeholders to {LOG_FILE}")

    print("\n🎉 Conversion complete!")

if __name__ == "__main__":
    process_files(SOURCE_FOLDER, DEST_FOLDER)
