import os

footer_old_str = "&copy; Copyright Burn-Out Unisex Fitness Studio 2026 - All Rights Reserved."
footer_new_str = """&copy; Copyright Burn-Out Unisex Fitness Studio 2026 - All Rights Reserved.<br>
                <a href="#" class="rks-studio-link" style="color: var(--color-primary); text-decoration: none; margin-top: 5px; display: inline-block; font-size: 0.9rem;">made by RKS-Studio</a>"""

files = [
    "index.html",
    "about.html",
    "branches.html",
    "franchise.html",
    "contact.html",
    "refund-policy.html",
    "privacy-policy.html",
    "terms-of-service.html"
]

base_path = r"d:\My websites projects\Burnout gym ondipudur\Burnout gym ondipudur"

for f in files:
    file_path = os.path.join(base_path, f)
    if not os.path.exists(file_path):
        print(f"File {f} not found.")
        continue

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
    
    # check if already added
    if "made by RKS-Studio" in content:
        print(f"Already updated {f}")
        continue
        
    new_content = content.replace(footer_old_str, footer_new_str)

    if new_content != content:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(new_content)
        print(f"Updated {f}")
    else:
        print(f"Footer string not found in {f}")
