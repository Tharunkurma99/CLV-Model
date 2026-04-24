import os

folder_path = r"power\test\ecommerce-cltv"
output_file = "project_structure.md"

def generate_structure(path, indent=0):
    structure = ""
    for item in sorted(os.listdir(path)):
        item_path = os.path.join(path, item)
        structure += "  " * indent + f"- {item}\n"
        if os.path.isdir(item_path):
            structure += generate_structure(item_path, indent + 1)
    return structure

markdown = f"# Project Structure for ecommerce-cltv-capstone\n\n{generate_structure(folder_path)}"

with open(output_file, "w", encoding="utf-8") as f:
    f.write(markdown)

print(f"Markdown saved to {output_file}")