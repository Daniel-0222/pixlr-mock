/**
 * Pixlr Mock - Main JavaScript
 * Handles navigation, dropdowns, mobile menu, and general interactions
 */

document.addEventListener('DOMContentLoaded', function () {

    // ---- Mobile Navigation Toggle ----
    const hamburger = document.getElementById('navHamburger');
    const navLinks = document.getElementById('navLinks');

    if (hamburger && navLinks) {
        hamburger.addEventListener('click', () => {
            navLinks.classList.toggle('open');
        });
    }

    // ---- Dropdown Menus (hover already works via CSS, but add click for mobile) ----
    document.querySelectorAll('.nav-dropdown').forEach(dropdown => {
        const toggle = dropdown.querySelector('.dropdown-toggle');
        if (toggle) {
            toggle.addEventListener('click', (e) => {
                e.stopPropagation();
                // Close other dropdowns
                document.querySelectorAll('.nav-dropdown.open').forEach(d => {
                    if (d !== dropdown) d.classList.remove('open');
                });
                dropdown.classList.toggle('open');
            });
        }
    });

    // Close dropdowns when clicking outside
    document.addEventListener('click', () => {
        document.querySelectorAll('.nav-dropdown.open').forEach(d => {
            d.classList.remove('open');
        });
    });

    // ---- Flash Message Auto-dismiss ----
    document.querySelectorAll('.flash-message').forEach(msg => {
        setTimeout(() => {
            msg.style.opacity = '0';
            msg.style.transform = 'translateX(100%)';
            setTimeout(() => msg.remove(), 300);
        }, 5000);
    });

    // ---- Smooth Scroll for Anchor Links ----
    document.querySelectorAll('a[href^="#"]').forEach(link => {
        link.addEventListener('click', (e) => {
            const target = document.querySelector(link.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // ---- Navbar scroll effect ----
    const nav = document.getElementById('mainNav');
    if (nav) {
        let lastScroll = 0;
        window.addEventListener('scroll', () => {
            const currentScroll = window.scrollY;
            if (currentScroll > 50) {
                nav.style.background = 'rgba(26,26,46,0.95)';
            } else {
                nav.style.background = 'rgba(26,26,46,0.9)';
            }
            lastScroll = currentScroll;
        });
    }

    // ---- Template Sort (client-side simulation) ----
    const templateSort = document.getElementById('templateSort');
    if (templateSort) {
        templateSort.addEventListener('change', () => {
            // In a real app this would re-fetch; here we just show it's interactive
            const grid = document.querySelector('.templates-grid');
            if (grid) {
                grid.style.opacity = '0.5';
                setTimeout(() => { grid.style.opacity = '1'; }, 300);
            }
        });
    }

    // ---- Generic file upload preview (for pages that need it) ----
    window.handleFileUpload = function (inputId, previewId) {
        const input = document.getElementById(inputId);
        const preview = document.getElementById(previewId);
        if (!input || !preview) return;

        input.addEventListener('change', () => {
            if (input.files && input.files[0]) {
                const reader = new FileReader();
                reader.onload = (e) => {
                    preview.style.backgroundImage = `url(${e.target.result})`;
                    preview.style.backgroundSize = 'cover';
                    preview.style.backgroundPosition = 'center';
                };
                reader.readAsDataURL(input.files[0]);
            }
        });
    };

    // ---- Keyboard shortcuts ----
    document.addEventListener('keydown', (e) => {
        // Ctrl/Cmd + S -> prevent default save
        if ((e.ctrlKey || e.metaKey) && e.key === 's') {
            e.preventDefault();
            const saveBtn = document.getElementById('editorSave');
            if (saveBtn) saveBtn.click();
        }
    });
});
