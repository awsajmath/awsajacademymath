/* window.AwsajProgress: which lessons a class has been taught. The "at a glance" panels read and write through it
   (lessons/intervention/pathway.js: "This strand at a glance"; index.html, MaGradeLessons: "This domain at a glance").
   The real store is the shared class Progress page (one teacher name + PIN, many classes; a mark = class + lesson key).
   It must define window.AwsajProgress BEFORE this file loads, or replace it later and fire the event below.

   The contract:
     classes()                      -> [{id, name}]   the teacher's classes ([] = none set up yet)
     current()                      -> id | null      the class that is open now (its marks are the ones shown)
     isTaught(classId, lessonKey)   -> boolean
     mark(classId, lessonKey, on)   -> Promise        save (on = true) or remove (on = false) one mark
     event 'awsaj-progress-change' on window          fire it after any change (marks, classes, the open class)
   lessonKey = the lesson's folder slug (lessons/<slug>/), e.g. "g3-divide-by-4".

   This file is only the default for when no store is loaded: no classes, nothing taught, nothing saved (no localStorage).
   With no classes, "Mark as taught" shows "Set up a class on the Progress page to mark lessons taught". */
(function () {
  'use strict';
  if (window.AwsajProgress) return;
  window.AwsajProgress = {
    classes: function () { return []; },
    current: function () { return null; },
    isTaught: function () { return false; },
    mark: function () { return Promise.resolve(false); }
  };
})();
