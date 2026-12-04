(() => {
  // 히어로 영상 요소가 없으면 아무것도 하지 않는다
  const video = document.getElementById("hero-film-video");
  if (!video) return;

  const frame = video.parentElement;
  const controls = frame
    ? frame.querySelector(".hero-film-controls")
    : document.querySelector(".hero-film-controls");
  const soundBtn = controls ? controls.querySelector('[data-action="sound"]') : null;
  const playBtn = controls ? controls.querySelector('[data-action="play"]') : null;

  // JS 동작 시 기본 브라우저 컨트롤을 숨기고 사용자 지정 버튼 영역을 표시한다
  video.removeAttribute("controls");
  if (controls) {
    controls.removeAttribute("hidden");
  }

  let userPaused = false;
  let hasUnmutedOnce = false;

  // 재생/일시정지 버튼 글자를 현재 재생 상태에 맞춘다
  function updatePlayButton() {
    if (!playBtn) return;
    playBtn.textContent = video.paused ? "재생" : "일시정지";
  }

  // 소리 켜기/끄기 버튼 글자와 aria-pressed 상태를 갱신한다
  function updateSoundButton() {
    if (!soundBtn) return;
    const isUnmuted = !video.muted;
    soundBtn.textContent = isUnmuted ? "소리 끄기" : "소리 켜기";
    soundBtn.setAttribute("aria-pressed", isUnmuted ? "true" : "false");
  }

  // play() Promise 실패 시 콘솔 오류 없이 버튼 상태만 "재생"으로 유지한다
  function tryPlay() {
    const playPromise = video.play();
    if (playPromise && typeof playPromise.catch === "function") {
      playPromise.catch(() => {
        updatePlayButton();
      });
    }
  }

  // 영상의 play/pause 이벤트에 맞춰 재생 버튼 글자를 갱신한다
  video.addEventListener("play", updatePlayButton);
  video.addEventListener("pause", updatePlayButton);

  // 재생/일시정지 버튼 클릭 처리
  if (playBtn) {
    playBtn.addEventListener("click", () => {
      if (video.paused) {
        userPaused = false;
        tryPlay();
      } else {
        userPaused = true;
        video.pause();
      }
    });
  }

  // 소리 켜기/끄기 버튼 클릭 처리
  if (soundBtn) {
    soundBtn.addEventListener("click", () => {
      if (video.muted) {
        video.muted = false;
        if (!hasUnmutedOnce) {
          hasUnmutedOnce = true;
          try {
            video.currentTime = 0;
          } catch (_) {
            // 메타데이터 로드 전 예외는 무시한다
          }
          userPaused = false;
          tryPlay();
        }
      } else {
        video.muted = true;
      }
      updateSoundButton();
    });
  }

  // 초기 버튼 상태 동기화
  updatePlayButton();
  updateSoundButton();

  // 동작 축소 설정과 데이터 절약 모드가 모두 꺼져 있을 때만 자동 재생한다
  const prefersReducedMotion =
    typeof window.matchMedia === "function" &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const saveData = Boolean(navigator.connection && navigator.connection.saveData);
  const autoOk = !prefersReducedMotion && !saveData;

  if (!autoOk) {
    return;
  }

  video.muted = true;
  updateSoundButton();

  // 화면에 25% 이상 보일 때 재생하고 벗어나면 일시정지한다
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting && entry.intersectionRatio >= 0.25) {
            if (!userPaused && video.paused) {
              tryPlay();
            }
          } else if (!video.paused) {
            video.pause();
          }
        });
      },
      { threshold: 0.25 }
    );
    observer.observe(video);
  } else {
    tryPlay();
  }
})();
