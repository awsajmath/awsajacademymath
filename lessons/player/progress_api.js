/* window.AwsajProgress: which lessons a class has been taught. The "at a glance" panels read and write through it
   (lessons/intervention/pathway.js: "This strand at a glance"; index.html, MaGradeLessons: "This domain at a glance").
   The real store is the shared class Progress page (one teacher name + PIN, many classes; a mark = class + lesson key).
   It must define window.AwsajProgress BEFORE this file loads, or replace it later and fire the event below.

   The contract:
     classes()                      -> [{id, name}]   the teacher's classes ([] = none set up yet)
     current()                      -> id | null      the class that is open now (its marks are the ones shown)
     isTaught(classId, lessonKey)   -> boolean
     mark(classId, lessonKey, on)   -> Promise        save (on = true) or remove (on = false) one mark
     startGrade(classId, strandId)  -> 'PK'|'K'|'G1'|'G2'|'G3'|'G4'|'G5' | null   where the class starts in an Intervention
                                       strand (null = no start set: every grade shows)
     setStartGrade(classId, strandId, grade) -> Promise   save it; grade = null clears it
     event 'awsaj-progress-change' on window          fire it after any change (marks, classes, the open class, a start grade)
   lessonKey = the lesson's folder slug (lessons/<slug>/), e.g. "g3-divide-by-4".
   strandId = the strand's slug (lessons/intervention/<slug>/), e.g. "fractions-decimals-percentages". One start per class
   per strand. The strand's "Starting at" chip (pathway.js) reads and writes it: grades before the start, in the order
   PK, K, G1 ... G5, are folded away on the page (never deleted). A store without startGrade is read as null.

   This file is only the default for when no store is loaded: no classes, nothing taught, nothing saved (no localStorage).
   With no classes, "Mark as taught" shows "Set up a class on the Progress page to mark lessons taught", and the
   "Starting at" picker shows "Set up a class on the Progress page to choose a starting grade. Until then every grade shows." */
(function () {
  'use strict';
  if (window.AwsajProgress) return;
  window.AwsajProgress = {
    classes: function () { return []; },
    current: function () { return null; },
    isTaught: function () { return false; },
    mark: function () { return Promise.resolve(false); },
    startGrade: function () { return null; },
    setStartGrade: function () { return Promise.resolve(false); }
  };
})();
