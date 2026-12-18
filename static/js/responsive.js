document.addEventListener('DOMContentLoaded', function () {
    var menuToggle = document.getElementById('menuToggle');
    var mainMenu = document.getElementById('mainMenu');

    function isMobileNav() {
        return window.matchMedia('(max-width: 720px)').matches;
    }

    if (menuToggle && mainMenu) {
        menuToggle.addEventListener('click', function (e) {
            e.stopPropagation();
            mainMenu.classList.toggle('open');
        });
    }

    document.querySelectorAll('.has-dropdown').forEach(function (item) {
        var link = item.querySelector(':scope > a');
        if (!link) return;

        link.addEventListener('click', function (e) {
            if (!isMobileNav()) return;
            e.preventDefault();
            item.classList.toggle('open');
        });
    });

    document.addEventListener('click', function (e) {
        if (mainMenu && !e.target.closest('.main-menu')) {
            mainMenu.classList.remove('open');
        }
    });

    window.addEventListener('resize', function () {
        if (!isMobileNav() && mainMenu) {
            mainMenu.classList.remove('open');
            document.querySelectorAll('.has-dropdown.open').forEach(function (el) {
                el.classList.remove('open');
            });
        }
    });


    var socialToggle = document.getElementById('socialToggle');
    var socialBar = document.getElementById('socialBar') || document.querySelector('.Social-media');
    var socialTimer = null;

    function isDesktopSocial() {
        return window.matchMedia('(min-width: 1270px)').matches;
    }

    function closeSocial() {
        if (socialBar) socialBar.classList.remove('social-open');
        if (socialTimer) {
            clearTimeout(socialTimer);
            socialTimer = null;
        }
    }

    function openSocial() {
        if (!socialBar || isDesktopSocial()) return;
        socialBar.classList.add('social-open');
        if (socialTimer) clearTimeout(socialTimer);
        socialTimer = setTimeout(closeSocial, 3000);
    }

    function resetSocialTimer() {
        if (socialBar && socialBar.classList.contains('social-open')) {
            if (socialTimer) clearTimeout(socialTimer);
            socialTimer = setTimeout(closeSocial, 3000);
        }
    }

    if (socialToggle) {
        socialToggle.addEventListener('click', function (e) {
            e.stopPropagation();
            if (isDesktopSocial()) return;

            if (socialBar.classList.contains('social-open')) {
                closeSocial();
            } else {
                openSocial();
            }
        });
    }

    if (socialBar) {
        socialBar.addEventListener('mouseenter', resetSocialTimer);
        socialBar.addEventListener('touchstart', resetSocialTimer, { passive: true });
        socialBar.addEventListener('click', resetSocialTimer);
    }

    document.addEventListener('click', function (e) {
        if (!e.target.closest('.Social-media') && !e.target.closest('.social-toggle')) {
            closeSocial();
        }
    });

    window.addEventListener('resize', function () {
        if (isDesktopSocial()) {
            closeSocial();
        }
    });
});