import re
import os
import base64

html_path = 'index.html'
img_dir = 'images'

if not os.path.exists(img_dir):
    os.makedirs(img_dir)

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Splitting to find IMGS object
parts = content.split('const IMGS={')
if len(parts) > 1:
    pre_content = parts[0]
    rest = parts[1]
    
    # Now find the end of IMGS. It's likely followed by 'const LOCAL=' or similar.
    # We can split by '};' and check if the next word is 'const LOCAL'
    # Actually, a safer way is to find 'const LOCAL='
    local_parts = rest.split('const LOCAL=[')
    if len(local_parts) == 1:
        local_parts = rest.split('const LOCAL = [')
    
    if len(local_parts) > 1:
        imgs_content = local_parts[0]
        post_content = '\nconst LOCAL=[' + local_parts[1]
        
        # Remove trailing '};\n' from imgs_content
        imgs_content = imgs_content.strip()
        if imgs_content.endswith('};'):
            imgs_content = imgs_content[:-2]
            
        new_imgs_lines = []
        pattern = r"([a-zA-Z0-9_]+)\s*:\s*'data:image/(.*?);base64,(.*?)'(,|$)"
        
        count = 0
        for m in re.finditer(pattern, imgs_content):
            key = m.group(1)
            ext = m.group(2)
            b64 = m.group(3)
            
            if ext == 'jpeg': ext = 'jpg'
            
            filename = f"{key}.{ext}"
            filepath = os.path.join(img_dir, filename)
            
            with open(filepath, 'wb') as img_file:
                img_file.write(base64.b64decode(b64))
                
            new_imgs_lines.append(f"\n  {key}: 'images/{filename}'")
            count += 1
            
        new_imgs_content = "const IMGS={" + ",".join(new_imgs_lines) + "\n};\n"
        
        new_content = pre_content + new_imgs_content + post_content
        
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(new_content)
            
        print(f"Successfully extracted {count} images and updated index.html")
    else:
        print("Could not find const LOCAL= after IMGS")
else:
    print("Could not find const IMGS={")
