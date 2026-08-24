function toggleMenu() {

    const menu = document.getElementById("mobileMenu");

    menu.classList.toggle("active");

}


/* ================= CLOSE MOBILE MENU ================= */

const links = document.querySelectorAll(".mobile-menu a");

links.forEach(function(link) {

    link.addEventListener("click", function() {

        document.getElementById("mobileMenu")
            .classList.remove("active");

    });

});


/* ================= IMAGE FADE ================= */

const images = document.querySelectorAll("img");

const observer = new IntersectionObserver(
    function(entries) {

        entries.forEach(function(entry) {

            if (entry.isIntersecting) {

                entry.target.classList.add("show");

            }

        });

    },
    {
        threshold: 0.1
    }
);


images.forEach(function(image) {

    observer.observe(image);

});