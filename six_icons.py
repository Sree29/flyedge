import os

files = [r'c:\Users\LEKSHMI\Desktop\flyedgeaccademy\index.html', r'c:\Users\LEKSHMI\Desktop\flyedgeaccademy\courses.html']

icon_map = {
    'BBA in Aviation and Hospitality Management': 'bi-airplane-fill',
    'BBA in Logistics and Supply Chain Management': 'bi-boxes',
    'BBA in Hospital Administration': 'bi-heart-pulse-fill',
    'Diploma / PG Diploma in Aviation and Hospitality Management': 'bi-compass-fill',
    'Diploma / PG Diploma in Logistics and Supply Chain Management': 'bi-truck',
    'Diploma / PG Diploma in Hospital Administration': 'bi-hospital-fill'
}

for file_path in files:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    parts = content.split('<div class="course-card"')
    new_parts = [parts[0]]
    for part in parts[1:]:
        # Find which course this is
        for course_title, new_icon in icon_map.items():
            if course_title in part:
                # Replace the icon in <i class="bi ..."></i>
                import re
                # The icon is always inside <div class="course-icon" ...><i class="bi ..."></i></div>
                # We can just substitute `<i class="bi .*?"></i>` within this part.
                # However, there might be other icons like <i class="bi bi-clock me-1"></i>.
                # The main course icon is large and inside a course-icon div.
                # Let's match `<div class="course-icon"[^>]*><i class="bi ([^"]*)"></i></div>`
                part = re.sub(r'(<div class="course-icon"[^>]*><i class="bi )[^"]*("></i></div>)', r'\g<1>' + new_icon + r'\g<2>', part)
                break
        new_parts.append(part)

    new_content = '<div class="course-card"'.join(new_parts)
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {os.path.basename(file_path)}")
