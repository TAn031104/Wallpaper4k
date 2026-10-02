import urllib.request
import json
import random
import time

def fetch_wallpapers(query, category_name, pages=2):
    results = []
    # Fetch multiple pages
    for page in range(1, pages + 1):
        url = f'https://wallhaven.cc/api/v1/search?q={urllib.parse.quote(query)}&categories=111&purity=100&sorting=random&page={page}'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        
        try:
            with urllib.request.urlopen(req) as response:
                data = json.loads(response.read().decode())
                for item in data['data']:
                    resolution = item['resolution']
                    thumb_url = item['thumbs']['large']
                    full_url = item['path']
                    title = item.get('id', 'Wallpaper')
                    # Create a neat title based on tags if available, else fallback
                    if 'tags' in item and len(item['tags']) > 0:
                        title = item['tags'][0]['name'].capitalize()
                    else:
                        title = f"{category_name} {title}"
                    
                    # Clean title
                    title = title.replace("'", "").replace('"', "")
                    
                    entry = f" {{t:'{title}', u:'{thumb_url}', fu:'{full_url}', r:'{resolution}', c:'{category_name}'}}"
                    results.append(entry)
            time.sleep(1) # Be nice to the API
        except Exception as e:
            print(f"Error fetching {query} page {page}: {e}")
    return results

categories = [
    ('anime', 'Anime', 3),
    ('space galaxy nebula', 'Vũ trụ', 2),
    ('city night', 'Thành phố', 2),
    ('minimalist', 'Tối giản', 2),
    ('abstract dark', 'Trừu tượng', 2),
    ('cyberpunk', 'Game', 2),
    ('nature landscape', 'Thiên nhiên', 2),
    ('supercar', 'Siêu xe', 2),
    ('wildlife animal', 'Thiên nhiên', 2)
]

all_new = []
for q, c_name, p in categories:
    print(f"Fetching {q}...")
    walls = fetch_wallpapers(q, c_name, p)
    all_new.extend(walls)
    print(f"Got {len(walls)} for {c_name}")

if all_new:
    with open('massive_wallpapers.txt', 'w', encoding='utf-8') as f:
        f.write(",\n".join(all_new) + ",\n")
    print(f"Successfully generated {len(all_new)} total wallpapers.")
else:
    print("Failed to fetch.")
