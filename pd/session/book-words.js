/* The words of a place to fill in, in book/book.html: the question beside it, or its row and column. Used by my-book.js (and the live view). */
window.AwsajBookWords = function (e, sec) {
  'use strict';
  var txt = function (x) { return x ? x.textContent.replace(/\s+/g, ' ').trim() : ''; }, own = function (x) { var c = x.cloneNode(true); [].forEach.call(c.querySelectorAll('textarea,[data-o],[data-w],[data-tick]'), function (y) { y.remove(); }); return txt(c); };
  var k = e.dataset.w || e.dataset.pick || '', n = /-row-(\d)-(.+)$/.exec(k), so = e.closest('.sort'), m, up = function (s) { return s.charAt(0).toUpperCase() + s.slice(1); };
  if (n) return 'Group ' + n[1] + ': ' + (n[2] === 'group' ? 'name' : n[2].replace(/-/g, ' '));
  if (e.dataset.pick && so) return txt(so.querySelector('h4')).replace(/^([A-Z]) /, '$1. ') + ': which pathway?';
  if ((m = /^a2-partner-(.)-pathway$/.exec(k))) return 'Partner ' + m[1].toUpperCase() + ': pathway';
  if ((m = /^a1b-(standard|priority|essential)$/.exec(k))) return 'How many lessons in ' + up(m[1]) + '?';
  if ((m = /^a3b-([abc])(-starting-grade)?$/.exec(k))) return 'Student ' + m[1].toUpperCase() + (m[2] ? ': starting grade' : ': which pathway?');
  if ((m = /^a6-answer-(\d+)$/.exec(k))) return 'Answer ' + m[1];
  if ((m = { 'a6-we-will-use-it-for': 'We will use it for', 'a5-1-we-choose': 'We choose', 'a5-3-what-will-we-print-circle-it': 'What will we print?' }[k])) return m;
  if (e.tagName === 'TD') {
    var r = e.parentNode, i = [].indexOf.call(r.children, e), H = e.closest('table').querySelector('tr').children[i], row = [].slice.call(r.children, 0, i).map(own).filter(function (x) { return x && x.length < 90 && !/^\d+$/.test(x); })[0];
    return (row ? row.replace(/\.$/, '') + ': ' : '') + txt(H).toLowerCase().replace(': by', ', by').replace(': i need', ', I need').replace(' (choose 2)', '');
  }
  var b = e.closest('.ln'), p = e.previousElementSibling;
  if (b && b.firstElementChild !== e) return (so ? txt(so.querySelector('h4')).replace(/^([A-Z]) /, '$1. ') + ': ' : '') + txt(b.firstElementChild);
  if (p && own(p)) return own(p); if (/^cover-/.test(k)) return own(e);
  for (var o = e.parentNode; o && o !== sec; o = o.parentNode) { var t = own(o); if (t) return t.replace(/^([A-D])(?=[A-Z])/, '$1. ').slice(0, 110); }
  return 'My notes';
};
