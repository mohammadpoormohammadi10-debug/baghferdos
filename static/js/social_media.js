document.addEventListener("DOMContentLoaded", function () {
  const socialBar = document.querySelector(".Social-media");
  const footer = document.querySelector(".site-footer");

  if (!socialBar || !footer) return;

  const observer = new IntersectionObserver(
    function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {

          socialBar.classList.add("hide-on-footer");
        } else {

          socialBar.classList.remove("hide-on-footer");
        }
      });
    },
    {
      rootMargin: "0px 0px -40% 0px",
      threshold: 0.05,
    },
  );

  observer.observe(footer);
});
