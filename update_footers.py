import os

footer_new = """    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-grid">
                <div class="footer-col">
                    <img src="assets/Burnout-Logo.png" alt="Burnout Logo" style="max-width: 200px; margin-bottom: var(--space-md);">
                    <h2 style="font-family: 'Barlow Condensed', sans-serif; font-size: 1.5rem; margin-bottom: 5px;">BURN-OUT Fitness Studio</h2>
                    <p style="color: var(--color-text-muted);">Fastest Growing GYM brand in Tamil Nadu that is built for Busy People. Turning Dreams Into Achievements.</p>
                </div>
                <div class="footer-col">
                    <h4>Quick Links</h4>
                    <ul class="footer-links">
                        <li><a href="index.html">HOME</a></li>
                        <li><a href="about.html">ABOUT</a></li>
                        <li><a href="#">GALLERY</a></li>
                        <li><a href="contact.html">CONTACT</a></li>
                        <li><a href="branches.html">BRANCHES</a></li>
                    </ul>
                </div>
                <div class="footer-col">
                    <h4>Opportunities</h4>
                    <ul class="footer-links">
                        <li><a href="branches.html">Branches</a></li>
                        <li><a href="franchise.html">Franchising</a></li>
                        <li><a href="refund-policy.html">Refund Policy</a></li>
                        <li><a href="privacy-policy.html">Privacy Policy</a></li>
                        <li><a href="terms-of-service.html">Terms of Service</a></li>
                    </ul>
                </div>
                <div class="footer-col">
                    <h4>Corporate Office</h4>
                    <ul class="footer-links">
                        <li>BURN-OUT Corporate Office,<br>Koyambedu, Chennai - 600092</li>
                        <li style="margin-top: 10px;"><a href="mailto:info@burnoutfitnessstudio.com">info@burnoutfitnessstudio.com</a></li>
                        <li><a href="tel:+917339411222">+91 73394 11222</a></li>
                    </ul>
                </div>
            </div>
            <div class="footer-bottom">
                &copy; Copyright Burn-Out Unisex Fitness Studio 2026 - All Rights Reserved.
            </div>
        </div>
    </footer>"""

footer_old_start = "    <!-- Footer -->"
footer_old_end = "</footer>"

files = [
    "about.html",
    "branches.html",
    "franchise.html",
    "contact.html",
    "refund-policy.html",
    "privacy-policy.html",
    "terms-of-service.html"
]

base_path = r"d:\My websites projects\Burnout gym ondipudur"

for f in files:
    file_path = os.path.join(base_path, f)
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
    
    start_idx = content.find(footer_old_start)
    end_idx = content.find(footer_old_end, start_idx) + len(footer_old_end)
    
    if start_idx != -1 and end_idx != -1:
        new_content = content[:start_idx] + footer_new + content[end_idx:]
        
        # update navbar brand too
        new_content = new_content.replace(
            '<a href="index.html" class="navbar-brand">BURN<span>OUT</span></a>',
            '<a href="index.html" class="navbar-brand">BURN<span style="color: var(--color-text);">OUT</span></a>'
        )

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(new_content)
        print(f"Updated {f}")
    else:
        print(f"Could not find footer in {f}")
