/* The home app's full-screen link (Tim, 5 Dec, NEXT_JOBS job 2; lessons/player/fullscreen-link.js draws the icon).
   The link opens the home page in a new tab on the same view:
   - the view keys the app keeps on this device (route: grade page, My Teaching or a page; the grade's tab, unit, pacing,
     domain and lesson list filters; the pathway and strand; Standards view; Stations settings; text size): carried in
     ?st= and written back before the app starts (fullscreen-link.js loads first, this file right after it);
   - an open pop-up in the hash: #parts=<lesson folder> (Parts), #stations=<lesson folder> (Stations, read by
     home/stations.js), #setup (My class, read by home/home.js), #calendar (the assessment calendar);
   - the scroll position (fullscreen-link.js, ?fsy=).
   The class setup (awsaj_class) is only filled in on a device that has none. No sign-ins and no progress in the URL. */
(function () {
  "use strict";
  var A = window.AwsajFullLink; if (!A) return;
  A.keepKeys([/^awsaj_(route|grade_sub_|lessons_|domain_open_|pacing_domains_|unit_|ccss_view$|pathway$|strand$|stations$|landing$|textzoom$|eelens$|teaching$|class$)/, "awsajAssess:pace", "awsajPathway:view"]);

  // which pop-up is open: the lesson it is for (Parts, Stations), or My class / the calendar
  var stationsL = null;
  function wrapStations() {
    var S = window.AwsajStations; if (!S || S._fl) return; S._fl = 1;
    var o = S.open; S.open = function (L) { stationsL = L; return o.apply(this, arguments); };
  }
  function on(id) { var e = document.getElementById(id); return !!(e && e.childElementCount); }
  function popup() {
    var H = window.AwsajHome || {};
    if (document.documentElement.classList.contains("sx-open") && on("maStationsHost") && stationsL && stationsL.path) return "stations=" + stationsL.path;
    var P = H.partsLesson && H.partsLesson(); if (P && P.path && document.getElementById("maParts")) return "parts=" + P.path + (P.wk ? "&pwk=" + P.wk : "");
    if (on("maSetupHost")) return "setup";
    if (on("maCalHost")) return "calendar";
    return "";
  }
  A.addState(function () { return { query: {}, hash: popup() }; });

  // the new tab: open the same pop-up once the app is there (Stations and My class open themselves from the hash)
  function ready(f) {
    var n = 0, t = setInterval(function () {
      if (window.ReactDOM && document.getElementById("maTop") && window.AwsajHome) { clearInterval(t); f(); } else if (++n > 150) clearInterval(t);
    }, 100);
  }
  function fromHash() {
    var h = location.hash || "", m = /^#parts=(lessons\/[a-z0-9-]+\/?)(?:&pwk=(W\d\d))?$/.exec(h);
    if (m) {
      var path = m[1].replace(/\/?$/, "/"), wk = m[2] || "";
      try { history.replaceState(history.state, "", location.href.split("#")[0]); } catch (e) { }
      ready(function () {
        fetch("lessons/index.json").then(function (r) { return r.ok ? r.json() : { lessons: [] }; }).catch(function () { return { lessons: [] }; }).then(function (ix) {
          var e = (ix.lessons || []).find(function (x) { return x.path === path; }) || {};
          var L = { path: path, title: e.title || path, grade: e.grade || "", sheet: e.sheet, extra: e.extra, kind: e.kind };
          if (wk) L.wk = wk;
          if (window.AwsajHome.openParts) window.AwsajHome.openParts(L);
        });
      });
    } else if (/^#calendar$/.test(h)) {
      try { history.replaceState(history.state, "", location.href.split("#")[0]); } catch (e) { }
      ready(function () { if (window.AwsajHome.openCalendar) window.AwsajHome.openCalendar(); });
    }
  }
  fromHash();
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", wrapStations); else wrapStations();
  setTimeout(wrapStations, 0);
})();
