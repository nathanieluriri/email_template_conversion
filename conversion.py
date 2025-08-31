import os
import re

def extract_placeholders_from_folder(folder_path, output_file="template_finder.txt"):
    placeholders = set()  # to avoid duplicates

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                    matches = re.findall(r"\[.*?\]", content)  # find [anything]
                    placeholders.update(matches)
            except Exception as e:
                print(f"Could not read {file_path}: {e}")

    # Write all unique placeholders into output file
    with open(output_file, "w", encoding="utf-8") as out:
        for ph in sorted(placeholders):
            out.write(ph + "\n")

    print(f"✅ Extracted {len(placeholders)} unique placeholders. Saved to {output_file}")


if __name__ == "__main__":
    folder = "before"  # your folder
    if os.path.exists(folder):
        extract_placeholders_from_folder(folder)
    else:
        print("Folder does not exist.")
