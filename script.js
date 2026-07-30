document.addEventListener('DOMContentLoaded', () => {
    
    // --- TAB NAVIGATION SYSTEM ---
    const navLinks = document.querySelectorAll('.nav-links a');
    const tabContents = document.querySelectorAll('.tab-content');

    function switchTab(tabId) {
        // Remove active class from all links and tabs
        navLinks.forEach(link => link.classList.remove('active'));
        tabContents.forEach(tab => tab.classList.remove('active'));

        // Add active class to corresponding link and tab
        const activeLink = document.querySelector(`.nav-links a[data-tab="${tabId}"]`);
        if(activeLink) activeLink.classList.add('active');
        
        const activeTab = document.getElementById(tabId);
        if(activeTab) activeTab.classList.add('active');

        // Close sidebar on mobile after clicking a link
        if(window.innerWidth <= 768) {
            sidebar.classList.remove('open');
        }
    }

    // Attach click events to nav links
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const tabId = link.getAttribute('data-tab');
            switchTab(tabId);
        });
    });

    // Make switchTab available globally for inline onclick handlers (e.g., hero button)
    window.switchTab = switchTab;


    // --- MOBILE SIDEBAR TOGGLE ---
    const sidebarToggle = document.getElementById('sidebar-toggle');
    const sidebar = document.getElementById('sidebar');

    if(sidebarToggle && sidebar) {
        sidebarToggle.addEventListener('click', () => {
            sidebar.classList.toggle('open');
        });
    }
});
