import base64
import os

try:
    # Read the image
    with open('0100.jpg', 'rb') as img_file:
        b64_string = base64.b64encode(img_file.read()).decode('utf-8')
    
    data_uri = f"data:image/jpeg;base64,{b64_string}"
    
    # Read HTML
    with open('index.html', 'r', encoding='utf-8') as html_file:
        content = html_file.read()
    
    # Replace
    if 'src="0100.jpg"' in content:
        new_content = content.replace('src="0100.jpg"', f'src="{data_uri}"')
        
        # Write back
        with open('index.html', 'w', encoding='utf-8') as html_file:
            html_file.write(new_content)
        print("Successfully replaced image with Base64.")
    else:
        print("Target string src=\"0100.jpg\" not found.")

except Exception as e:
    print(f"Error: {e}")
