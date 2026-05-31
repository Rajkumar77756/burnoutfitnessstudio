import glob
import re

html_files = glob.glob('*.html')

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if footer already has Follow Us to avoid duplicates
    if "<h4>Follow Us</h4>" in content:
        continue
        
    # Replace the existing placeholder icons and add the new column
    # The existing empty icons are in the 4th column. Let's remove them to keep it clean.
    old_empty_icons = """                    <div style="margin-top: 20px; display: flex; gap: 15px;">
                        <a href="#" style="color: white; font-size: 1.5rem;">&#9635;</a>
                        <a href="#" style="color: white; font-size: 1.5rem;">&#9635;</a>
                        <a href="#" style="color: white; font-size: 1.5rem;">&#9635;</a>
                    </div>"""
    content = content.replace(old_empty_icons, "")

    # Add the 5th column before the closing div of footer-grid
    new_column = """
                <div class="footer-col">
                    <h4>Follow Us</h4>
                    <div style="display: flex; gap: 15px; margin-top: 15px;">
                        <a href="#" style="color: white; transition: color 0.3s;" onmouseover="this.style.color='var(--color-primary)'" onmouseout="this.style.color='white'">
                            <svg width="30" height="30" viewBox="0 0 24 24" fill="currentColor"><path d="M21.58 7.19c-.23-.86-.91-1.54-1.77-1.77C18.25 5 12 5 12 5s-6.25 0-7.81.42c-.86.23-1.54.91-1.77 1.77C2 8.75 2 12 2 12s0 3.25.42 4.81c.23.86.91 1.54 1.77 1.77C5.75 19 12 19 12 19s6.25 0 7.81-.42c.86-.23 1.54-.91 1.77-1.77C22 15.25 22 12 22 12s0-3.25-.42-4.81zM10 15V9l5.2 3-5.2 3z"/></svg>
                        </a>
                        <a href="#" style="color: white; transition: color 0.3s;" onmouseover="this.style.color='var(--color-primary)'" onmouseout="this.style.color='white'">
                            <svg width="30" height="30" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.16c3.2 0 3.58.01 4.85.07 3.25.15 4.77 1.69 4.92 4.92.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.15 3.23-1.66 4.77-4.92 4.92-1.27.06-1.64.07-4.85.07s-3.58-.01-4.85-.07c-3.26-.15-4.77-1.7-4.92-4.92-.06-1.27-.07-1.64-.07-4.85s.01-3.58.07-4.85c.15-3.23 1.66-4.77 4.92-4.92 1.27-.06 1.64-.07 4.85-.07M12 0C8.74 0 8.33.01 7.05.07c-4.27.2-5.78 1.71-5.98 5.98C1.01 8.33 1 8.74 1 12s.01 3.67.07 4.95c.2 4.27 1.71 5.78 5.98 5.98 1.28.06 1.69.07 4.95.07s3.67-.01 4.95-.07c4.27-.2 5.78-1.71 5.98-5.98.06-1.28.07-1.69.07-4.95s-.01-3.67-.07-4.95c-.2-4.27-1.71-5.78-5.98-5.98C15.67.01 15.26 0 12 0zm0 5.84A6.16 6.16 0 1 0 18.16 12 6.16 6.16 0 0 0 12 5.84zm0 10.16A4 4 0 1 1 16 12a4 4 0 0 1-4 4zm5.22-9.6a1.44 1.44 0 1 1-2.88 0 1.44 1.44 0 0 1 2.88 0z"/></svg>
                        </a>
                        <a href="#" style="color: white; transition: color 0.3s;" onmouseover="this.style.color='var(--color-primary)'" onmouseout="this.style.color='white'">
                            <svg width="30" height="30" viewBox="0 0 24 24" fill="currentColor"><path d="M22.67 0H1.33C.6 0 0 .6 0 1.33v21.34C0 23.4.6 24 1.33 24h11.49v-9.28H9.69v-3.62h3.13V8.41c0-3.1 1.89-4.79 4.66-4.79 1.33 0 2.46.1 2.8.14v3.24l-1.92.01c-1.5 0-1.79.72-1.79 1.76v2.31h3.58l-.47 3.62h-3.11V24h6.11c.73 0 1.33-.6 1.33-1.33V1.33C24 .6 23.4 0 22.67 0z"/></svg>
                        </a>
                    </div>
                </div>
            </div>
            <div class="footer-bottom">"""
            
    content = content.replace("            </div>\n            <div class=\"footer-bottom\">", new_column)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {filepath}")
