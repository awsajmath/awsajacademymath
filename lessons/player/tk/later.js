/* The tool kit comes after the lesson is ready (Tim, 25 Dec: a lesson's buttons were ready in 13.7 seconds on slow internet, now about 4).
   tools.js writes this file in place of the kit's 118 files. It gives the player every tool's name (tk/names.js, made by
   lessons/_kit/build_tool_names.js) and a small stand-in for window.AwsajTK. The files load when the page has loaded, or at once when a tool is tapped.
   A tool tapped before they are here opens by itself when they are.
     window.AwsajToolsLoad()   load them now -> a promise, done when every tool can open
     window.AwsajToolsReady    the same promise, without asking for them sooner
     event 'awsaj:tools'       on window, once, when they are here */
(function () {
  'use strict';
  const FILES = window.AwsajToolFiles, NAMES = window.AwsajToolNames, me = document.currentScript && document.currentScript.src;
  if (window.AwsajTK || !FILES || !NAMES || !me) return;
  const DIR = me.replace(/tk\/later\.js(\?.*)?$/, '');
  // X0: the older tools (tools.js, tools2.js). The kit's files wrap them there, as they always did. The player gets Y: the same names, each opening the tool in X0
  const X0 = window.LESSON_TOOLS_EXTRA, Y = {};
  let ready = false, asked = false, done;
  window.AwsajToolsReady = new Promise(ok => { done = ok; });
  const toast = t => { try { window.AwsajPlayer.nav.toast(t); } catch (e) { /* no player yet */ } };
  // a tool opened before the tools are here (player.js asks for every tool): true = it waits, and opens by itself. The last one tapped wins
  let want = null;
  window.AwsajToolWait = run => {
    if (ready) return false;
    want = run; setTimeout(() => { if (want === run && !ready) toast('Getting the tool ready…'); }, 250);
    window.AwsajToolsLoad().then(() => { if (want === run) { want = null; run(); } });
    return true;
  };
  NAMES.tools.forEach(([k, label]) => { Y[k] = [label, function () { return X0[k] && X0[k][1].apply(this, arguments); }]; });
  window.LESSON_TOOLS_EXTRA = Y;

  // the stand-in: what the player asks of the kit before it is here. tk.js puts the real one in its place
  const get = (k, d) => { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } };
  const set = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* private mode */ } };
  const defs = {}; NAMES.defs.forEach(([k, short, beta]) => { defs[k] = { short, beta }; });
  const beta = () => get('awsajPlayer:newTools', 1) !== 0, KEY = 'awsajTK:loadProblem2';
  let at = null;
  const stub = window.AwsajTK = { later: true, defs, beta, wants: k => !!defs[k] && beta() && defs[k].beta !== false, setBeta: on => set('awsajPlayer:newTools', on ? 1 : 0),
    loadProblem: () => { try { return localStorage.getItem(KEY) !== 'false'; } catch (e) { return true; } }, setLoadProblem: on => { try { localStorage.setItem(KEY, on ? 'true' : 'false'); } catch (e) { /* private mode */ } },
    open: () => toast('The tools could not load. Check the internet, then open the lesson again.'),      // reached only when tk.js did not come
    // the class moved to another problem before the tools were here: the tabs of last time stay closed (aplus.js)
    problemChanged: () => { try { const q = window.AwsajPlayer.currentProblem(), N = window.AwsajPlayer.nav, now = q ? q.key || q.label || 'slide' : 'none:' + N.mode() + ':' + N.cur(); if (at != null && at !== now) stub.moved = true; at = now; } catch (e) { /* not ready */ } } };

  function finish() {
    window.LESSON_TOOLS_EXTRA = Y;
    // a tool newer than tk/names.js still gets its place in the list
    const T = (window.AwsajPlayer || {}).TOOLS; Object.keys(X0).forEach(k => { if (!Y[k]) { Y[k] = X0[k]; if (T && !T[k]) T[k] = X0[k]; console.warn('tk/names.js is old: run node lessons/_kit/build_tool_names.js', k); } });
    ready = true; window.AwsajTK.moved = stub.moved; done();
    try { if (window.AwsajTK.problemChanged) window.AwsajTK.problemChanged(); } catch (e) { /* no problem on screen */ }
    window.dispatchEvent(new Event('awsaj:tools'));
  }
  window.AwsajToolsLoad = () => {
    if (asked) return window.AwsajToolsReady; asked = true;
    window.LESSON_TOOLS_EXTRA = X0;
    let left = FILES.length;
    const one = () => { if (--left) return;
      // the kit's styles are asked for by its files: the first tool opens with them in place (3 seconds at most)
      const css = [...document.querySelectorAll('link[rel="stylesheet"][href*="/tk/"]')].filter(l => !l.sheet);
      Promise.race([Promise.all(css.map(l => new Promise(ok => { l.addEventListener('load', ok); l.addEventListener('error', ok); }))), new Promise(ok => setTimeout(ok, 3000))]).then(finish); };
    FILES.forEach(f => { const s = document.createElement('script'); s.async = false; s.src = DIR + f; s.onload = one;
      s.onerror = () => { console.warn('tool file did not load', f); one(); }; document.head.appendChild(s); });
    return window.AwsajToolsReady;
  };
  // first the problem types, which the Steps need (cpa.js), then the tools; a tapped tool does not wait for that
  const soon = () => setTimeout(() => (window.AwsajTypesLoad ? window.AwsajTypesLoad() : Promise.resolve()).then(window.AwsajToolsLoad), 0);
  if (document.readyState === 'complete') soon(); else window.addEventListener('load', soon);
})();
