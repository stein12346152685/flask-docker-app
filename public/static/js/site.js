document.documentElement.classList.add("js");

(() => {
  const video = document.querySelector(".hero-video");
  const toggle = document.querySelector(".play-toggle");
  const bar = document.querySelector(".bar");
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let userPaused = reduced;

  const sync = () => {
    const paused = video.paused;
    toggle.setAttribute("aria-pressed", String(paused));
    toggle.setAttribute("aria-label", paused ? "Play video" : "Pause video");
  };

  const play = () => video.play().catch(() => {}).finally(sync);

  if (video) {
    if (!reduced) play(); else sync();
    video.addEventListener("play", sync);
    video.addEventListener("pause", sync);

    toggle.addEventListener("click", () => {
      if (video.paused) { userPaused = false; play(); }
      else { userPaused = true; video.pause(); }
    });

    // Save battery: pause when the hero scrolls out of view.
    new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting && !userPaused) play();
      else if (!entry.isIntersecting) video.pause();
    }, { threshold: 0.15 }).observe(video);
  }

  const hero = document.querySelector(".hero");
  new IntersectionObserver(([entry]) => {
    bar.classList.toggle("is-solid", !entry.isIntersecting);
  }, { rootMargin: "-64px 0px 0px 0px" }).observe(hero);
})();
