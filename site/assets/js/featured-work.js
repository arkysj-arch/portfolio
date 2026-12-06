(() => {
  const video = document.getElementById("featured-video");
  if (!video) return;

  const prefersReducedMotion =
    typeof window.matchMedia === "function" &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const saveData = Boolean(navigator.connection && navigator.connection.saveData);
  if (prefersReducedMotion || saveData) return;

  function tryPlay() {
    const p = video.play();
    if (p && typeof p.catch === "function") p.catch(() => {});
  }

  let preloaded = false;
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting && entry.intersectionRatio >= 0.25) {
            if (!preloaded) {
              video.preload = "auto";
              preloaded = true;
            }
            tryPlay();
          } else if (!video.paused) {
            video.pause();
          }
        });
      },
      { threshold: 0.25 }
    );
    observer.observe(video);
  } else {
    video.preload = "auto";
    tryPlay();
  }
})();
