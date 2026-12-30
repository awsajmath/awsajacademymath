// The Show me tests hold real problems, typed in with their answers. Lessons get new problems, so a case can point at a problem that
// is not there any more, or at a tool its problem does not offer any more. Such a case plays too, but when it fails it is left out and
// named at the end; when more than half of a test's cases are left out the test fails: then it needs new ones. (That every tool in every
// lesson ends on its problem's answer is checked before each publish by lessons/_kit/tool_check.js; these tests look at the pictures
// and the motion.)
//   still(p, [answers]) -> are they in the words or the answer of the problem on the screen? (yes too when the page holds no answer)
//   keyed(p, [blue answers]) -> does the tool end on the answer that the page itself holds? Then a case whose typed answer differs has another
//   problem now: its step count, kind and answer are not looked at, its picture still is. (no when the page holds no answer)
//   report(names left out, how many cases) -> are enough left?
'use strict';
const toks = t => String(t).replace(/[\u00a0\u202f]/g, ' ').replace(/(\d),(?=\d{3}\b)/g, '$1').toLowerCase().match(/[−-]?\d+(?:\.\d+)?|[a-z]{3,}/g) || [];
const bare = t => t.replace(/^[−-]/, '');
const look = async (p, want, none) => { const r = await p.evaluate(() => { const TK = window.AwsajTK, el = TK && TK.probEl && TK.probEl(); if (!el) return null;
    const A = [...el.querySelectorAll('.answer, .ylist .a, .wansv')].map(x => TK.textOf(x, true)).join(' '); return { key: A, all: [TK.textOf(el, true), TK.textOf(el), A, ...[...el.querySelectorAll('svg text')].map(x => x.textContent)].join(' ') }; });
  if (!r || !r.key.trim()) return none; const have = new Set(toks(r.all).flatMap(x => [x, bare(x)])), w = [].concat(want).filter(x => x != null && x !== '').flatMap(toks);
  return w.every(x => have.has(x) || have.has(bare(x))); };
const still = (p, want) => look(p, want, true), keyed = (p, got) => got.length ? look(p, got, false) : false;
const report = (gone, all) => { if (gone.length) console.log(`${gone.length} of ${all} cases are left out, the lesson has another problem or other tools there now: ${gone.join(', ')}`); return gone.length <= all / 2; };
module.exports = { still, keyed, report };
