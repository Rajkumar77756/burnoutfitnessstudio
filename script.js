document.addEventListener('DOMContentLoaded', () => {
    // Mobile Menu Toggle
    const mobileToggle = document.querySelector('.mobile-toggle');
    const navLinks = document.querySelector('.nav-links');
    
    if (mobileToggle) {
        mobileToggle.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            mobileToggle.innerHTML = navLinks.classList.contains('active') ? '&times;' : '&#9776;';
        });
    }

    // Sticky Navbar Background
    const navbar = document.querySelector('.navbar');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.style.background = 'rgba(0, 0, 0, 0.6)';
            navbar.style.boxShadow = 'var(--glass-shadow)';
        } else {
            navbar.style.background = 'rgba(0, 0, 0, 0.2)';
            navbar.style.boxShadow = 'none';
        }
    });

    // Form Submission & Ticket Generation
    const trialForm = document.getElementById('trial-form');
    const modalOverlay = document.getElementById('ticket-modal');
    const closeModal = document.querySelector('.close-modal');
    
    if (trialForm) {
        trialForm.addEventListener('submit', (e) => {
            e.preventDefault();
            
            // Get form values
            const name = document.getElementById('tf-name').value;
            const phone = document.getElementById('tf-phone').value;
            const plan = document.getElementById('tf-plan').value;
            const date = new Date().toLocaleDateString();
            
            // Populate Ticket
            document.getElementById('ticket-name').textContent = name;
            document.getElementById('ticket-date').textContent = date;
            document.getElementById('ticket-plan').textContent = plan;
            
            // Generate simple QR Code placeholder with an API
            const qrImg = document.createElement('img');
            qrImg.src = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=Burnout-${name}-${phone}`;
            qrImg.alt = "QR Code";
            qrImg.style.width = '100%';
            qrImg.style.height = '100%';
            
            const qrContainer = document.querySelector('.qr-placeholder');
            qrContainer.innerHTML = '';
            qrContainer.appendChild(qrImg);
            
            // Show Modal
            modalOverlay.classList.add('active');
            
            // Reset Form
            trialForm.reset();
        });
    }
    
    if (closeModal) {
        closeModal.addEventListener('click', () => {
            modalOverlay.classList.remove('active');
        });
    }
    
    if (modalOverlay) {
        modalOverlay.addEventListener('click', (e) => {
            if (e.target === modalOverlay) {
                modalOverlay.classList.remove('active');
            }
        });
    }
    
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                e.preventDefault();
                
                // Close mobile menu if open
                if (navLinks && navLinks.classList.contains('active')) {
                    navLinks.classList.remove('active');
                    if (mobileToggle) mobileToggle.innerHTML = '&#9776;';
                }
                
                window.scrollTo({
                    top: targetElement.offsetTop - 80,
                    behavior: 'smooth'
                });
            }
        });
    });

    // RKS Studio Link Logic
    const rksLinks = document.querySelectorAll('.rks-studio-link');
    rksLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const phoneNumber = '+919952775428';
            const displayStr = '+91 9952775428';
            const isMobile = /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent);
            
            if (isMobile) {
                window.location.href = `tel:${phoneNumber}`;
            } else {
                if (navigator.clipboard && window.isSecureContext) {
                    navigator.clipboard.writeText(displayStr).then(() => {
                        alert(`Phone number ${displayStr} copied to clipboard! You can use it to call us from your phone.`);
                    }).catch(err => {
                        prompt('Copy our phone number to call us:', displayStr);
                    });
                } else {
                    prompt('Copy our phone number to call us:', displayStr);
                }
            }
        });
    });
});
