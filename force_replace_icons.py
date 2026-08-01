import re

files = [r'c:\Users\LEKSHMI\Desktop\flyedgeaccademy\index.html', r'c:\Users\LEKSHMI\Desktop\flyedgeaccademy\courses.html']

icon_map = {
    'BBA in Aviation and Hospitality Management': 'bi-airplane-fill',
    'BBA in Logistics and Supply Chain Management': 'bi-boxes',
    'BBA in Hospital Administration': 'bi-heart-pulse-fill',
    'Diploma / PG Diploma in Aviation and Hospitality Management': 'bi-compass-fill',
    'Diploma / PG Diploma in Logistics and Supply Chain Management': 'bi-truck',
    'Diploma / PG Diploma in Hospital Administration': 'bi-clipboard2-pulse-fill'
}

for file_path in files:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    parts = content.split('<div class="course-card"')
    new_parts = [parts[0]]
    for part in parts[1:]:
        for course_title, new_icon in icon_map.items():
            if course_title in part:
                # Find the <i class="bi ..."></i> inside the course-icon div.
                # We can do this safely by replacing the first occurrence of <i class="bi .*?">
                part = re.sub(r'<i class="bi [^"]*"></i>', f'<i class="bi {new_icon}"></i>', part, count=1)
                break
        new_parts.append(part)

    new_content = '<div class="course-card"'.join(new_parts)
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file_path}")
