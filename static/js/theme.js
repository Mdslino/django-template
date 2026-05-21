document.addEventListener('DOMContentLoaded', function() {
    const root = document.documentElement;
    const toggles = [
        document.getElementById('theme-toggle'),
        document.getElementById('navbar-theme-toggle'),
    ].filter(Boolean);

    function setIcon(theme) {
        toggles.forEach(function(toggle) {
            const icon = toggle.querySelector('i');
            if (!icon) return;
            icon.className = theme === 'dark' ? 'bi bi-sun' : 'bi bi-moon-stars';
        });
    }

    function setTheme(theme) {
        root.setAttribute('data-bs-theme', theme);
        localStorage.setItem('theme', theme);
        setIcon(theme);
    }

    toggles.forEach(function(toggle) {
        toggle.addEventListener('click', function() {
            const currentTheme = root.getAttribute('data-bs-theme') || 'light';
            setTheme(currentTheme === 'dark' ? 'light' : 'dark');
        });
    });

    setIcon(root.getAttribute('data-bs-theme') || 'light');
});
