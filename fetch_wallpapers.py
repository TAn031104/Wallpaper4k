import urllib.request
import json
import random

def fetch_wallpapers(query, category_name, count=25):
    url = f'https://wallhaven.cc/api/v1/search?q={urllib.parse.quote(query)}&categories=111&purity=100&sorting=random'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    
    results = []
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            for item in data['data'][:count]:
                resolution = item['resolution']
                thumb_url = item['thumbs']['large']
                full_url = item['path']
                title = item.get('id', 'Wallpaper') # Use ID as a fallback title
                # We can construct a nice title
                title = f"{category_name} {title}"
                
                entry = f" {{t:'{title}', u:'{thumb_url}', fu:'{full_url}', r:'{resolution}', c:'{category_name}'}}"
                results.append(entry)
    except Exception as e:
        print(f"Error fetching {query}: {e}")
    return results

nature_wallpapers = fetch_wallpapers('nature landscape', 'Thiên nhiên', 25)
car_wallpapers = fetch_wallpapers('supercar', 'Siêu xe', 25)

all_new = nature_wallpapers + car_wallpapers

if all_new:
    with open('new_wallpapers.txt', 'w', encoding='utf-8') as f:
        f.write(",\n".join(all_new) + ",\n")
    print(f"Successfully generated {len(all_new)} wallpapers.")
else:
    print("Failed to fetch.")
