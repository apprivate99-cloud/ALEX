// Barcode reading. Uses a bundled decoder rather than the browser's own, which iPhones lack.
(function (root) {
  'use strict';
  let loading, detector, stream, run = 0;
  const FORMATS = ['ean_13', 'ean_8', 'upc_a', 'upc_e'];

  function load() {
    return loading ||= new Promise((res, rej) => {
      const s = document.createElement('script');
      s.src = 'vendor/barcode-detector.js';
      s.onload = () => {
        const api = root.BarcodeDetectionAPI;
        api.prepareZXingModule({ overrides: { locateFile: (p, pre) => p.endsWith('.wasm') ? new URL('vendor/zxing_reader.wasm', document.baseURI).href : pre + p } });
        detector = new api.BarcodeDetector({ formats: FORMATS });
        res();
      };
      s.onerror = () => { loading = null; rej(new Error('decoder')); };
      document.head.append(s);
    });
  }
  function pick(found) {
    for (const b of found) {
      const code = Plan.normalise(b.rawValue, b.format);
      if (Plan.validCode(code)) return code;
    }
    return null;
  }
  function stop() {
    run++;
    if (stream) stream.getTracks().forEach(t => t.stop());
    stream = null;
  }
  // Resolves once the camera is live; onCode fires once, then the camera stops.
  async function start(video, onCode, onFail) {
    stop();
    const mine = run;
    if (!navigator.mediaDevices?.getUserMedia) throw new DOMException('no camera', 'NotFoundError');
    const s = await navigator.mediaDevices.getUserMedia({ audio: false, video: { facingMode: { ideal: 'environment' }, width: { ideal: 1280 }, height: { ideal: 720 } } });
    if (mine !== run) { s.getTracks().forEach(t => t.stop()); return null; }
    stream = s;
    const track = s.getVideoTracks()[0], caps = track.getCapabilities?.() || {};
    if (caps.focusMode?.includes('continuous')) track.applyConstraints({ advanced: [{ focusMode: 'continuous' }] }).catch(() => {});
    video.srcObject = s;
    await video.play();
    await load();
    let fails = 0;
    (async function loop() {
      while (mine === run) {
        try {
          const code = video.readyState >= 2 ? pick(await detector.detect(video)) : null;
          fails = 0;
          if (code && mine === run) { stop(); navigator.vibrate?.(60); onCode(code); return; }
        } catch (e) { if (++fails > 8) { if (mine === run) { stop(); onFail(e); } return; } }
        await new Promise(r => setTimeout(r, 120));
      }
    })();
    return { torch: caps.torch ? on => track.applyConstraints({ advanced: [{ torch: on }] }) : null };
  }
  async function fromFile(file) {
    await load();
    const img = await createImageBitmap(file);
    // Phone photos are huge; shrinking them makes decoding quicker and no less accurate.
    for (const max of [1600, 800]) {
      const k = Math.min(1, max / Math.max(img.width, img.height)), c = document.createElement('canvas');
      c.width = img.width * k; c.height = img.height * k;
      c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
      const code = pick(await detector.detect(c));
      if (code) return code;
    }
    return null;
  }
  root.Scanner = { start, stop, fromFile };
})(this);
