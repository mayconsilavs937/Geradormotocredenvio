import base64
import re
import os

def replace_logo():
    logo_path = 'motocred_logo.png'
    html_path = 'index.html'

    if not os.path.exists(logo_path):
        print(f"Error: {logo_path} not found.")
        return

    # 1. Read and encode the new logo
    with open(logo_path, 'rb') as img_file:
        b64_string = base64.b64encode(img_file.read()).decode('utf-8')
    
    # Determine mime type based on extension
    mime_type = 'image/png' if logo_path.lower().endswith('.png') else 'image/jpeg'
    new_src = f"data:{mime_type};base64,{b64_string}"

    # 2. Read index.html
    with open(html_path, 'r', encoding='utf-8') as html_file:
        content = html_file.read()

    # 3. Replace the existing base64 logo
    # The existing logo uses data:image/jpeg;base64,... 
    # We will use regex to find src="data:image/..." and replace the content
    # We target the specific long base64 strings used for the logo.
    
    # Regex to match src="data:image/(jpeg|png);base64,..."
    # We'll use a non-greedy match for the quote
    pattern = r'src="data:image/(jpeg|png);base64,[^"]+"'
    
    # We only want to replace the logo, not other things if any.
    # However, looking at the file, the only base64 images are the logos.
    # We will replace all occurrences.
    
    new_content, count = re.subn(pattern, f'src="{new_src}"', content)

    if count > 0:
        with open(html_path, 'w', encoding='utf-8') as html_file:
            html_file.write(new_content)
        print(f"Successfully replaced {count} occurrences of the logo.")
    else:
        print("No base64 image sources found to replace.")

if __name__ == "__main__":
    replace_logo()
