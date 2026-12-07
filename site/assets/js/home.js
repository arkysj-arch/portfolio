(() => {
  const videos = document.querySelectorAll("video[data-autoplay]");
  if (!videos.length) return;

  const prefersReducedMotion =
    typeof window.matchMedia === "function" &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const saveData = Boolean(navigator.connection && navigator.connection.saveData);

  if (prefersReducedMotion || saveData) return;

  function tryPlay(video) {
    const playPromise = video.play();
    if (playPromise && typeof playPromise.catch === "function") {
      playPromise.catch(() => {});
    }
  }

  if (!("IntersectionObserver" in window)) {
    videos.forEach((video) => {
      video.preload = "auto";
      tryPlay(video);
    });
    return;
  }

  const preloaded = new WeakSet();
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        const video = entry.target;
        if (entry.isIntersecting && entry.intersectionRatio >= 0.25) {
          if (!preloaded.has(video)) {
            video.preload = "auto";
            preloaded.add(video);
          }
          tryPlay(video);
        } else if (!video.paused) {
          video.pause();
        }
      });
    },
    { threshold: 0.25 }
  );

  videos.forEach((video) => observer.observe(video));
})();
