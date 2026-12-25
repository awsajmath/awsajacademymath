/* The Google Form choice in the Assign panel (Tim, 24 Dec). The teacher signs in with Google, and this makes a quiz Form in the
   teacher's own Drive that marks itself: one answer in each box and the picture on every box (form-questions.js + form-own.json).
   The site has no server and keeps nothing: the sign-in lasts until the tab closes, and drive.file opens only the files made here.
     AwsajFormGoogle.on('g5-fractions-b/standard-pre') -> has the choice?    ready() loads Google's sign-in, before the press
     make(key, title, say) -> { id, edit, view, boxes, paper: [question numbers that stay on paper] }
   Pictures are read by Google from the public repository, because the img folders are not on the site. */
(function () {
  'use strict';
  if (window.AwsajFormGoogle) return;
  const ON = ['*'], NOT = /^diagnostic\//;   // everything (or a list of assessments), but not a paper that has no list of questions
  const CLIENT = '721119858166-kug2hobh1dm6flrbipccnh5h9bk7h9v3.apps.googleusercontent.com', SCOPE = 'https://www.googleapis.com/auth/drive.file';
  const HERE = document.currentScript.src.replace(/form-google\.js.*$/, ''), ROOT = new URL('../../', HERE).href, PICS = 'https://raw.githubusercontent.com/awsajmath/awsajacademymath/main';
  const FORMS = 'https://forms.googleapis.com/v1/forms', DRIVE = 'https://www.googleapis.com/drive/v3/files/';
  const on = k => !NOT.test(k) && (ON.includes('*') || ON.includes(k)), script = u => new Promise((ok, no) => { const s = document.createElement('script'); s.src = u; s.onload = ok; s.onerror = () => no(new Error('load')); document.head.append(s); });
  const oops = (code, m) => Object.assign(new Error(m || code), { code }), wait = ms => new Promise(r => setTimeout(r, ms));
  let libs, token = '', until = 0;
  function ready() {
    if (!libs) libs = Promise.all([window.AwsajForms || script(HERE + 'form-questions.js'), (window.google && google.accounts && google.accounts.oauth2) || script('https://accounts.google.com/gsi/client')]).catch(e => { libs = null; throw e; });
    return libs;
  }

  // call this straight from the press: a browser stops a sign-in window that opens later
  function signIn() {
    if (token && Date.now() < until) return Promise.resolve(token);
    return new Promise((ok, no) => {
      if (!(window.google && google.accounts && google.accounts.oauth2)) return no(oops('load'));
      google.accounts.oauth2.initTokenClient({
        client_id: CLIENT, scope: SCOPE,
        callback: r => { if (r.error) return no(oops(r.error === 'access_denied' ? 'denied' : 'blocked', r.error)); if (!google.accounts.oauth2.hasGrantedAllScopes(r, SCOPE)) return no(oops('denied')); token = r.access_token; until = Date.now() + (r.expires_in - 120) * 1000; ok(token); },
        error_callback: e => no(oops(e.type === 'popup_failed_to_open' ? 'popup' : 'closed', e.type))
      }).requestAccessToken();
    });
  }
  async function call(method, url, body) {
    for (let t = 0; ; t++) {
      const r = await fetch(url, { method, headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
      if (r.ok) return r.json();
      if (t < 3 && (r.status === 429 || r.status >= 500) && !(method === 'POST' && url === FORMS)) { await wait(1000 * 2 ** t); continue; }   // never make the Form twice
      const e = await r.json().catch(() => ({})); if (r.status === 401) token = '';
      throw oops(r.status === 403 ? 'blocked' : 'google', (e.error && e.error.message) || 'Google ' + r.status);
    }
  }

  async function questions(key) {
    if (/^quiz-/.test(key)) await script(ROOT + 'lessons/player/databundles.js');   // the weekly quizzes' questions are packed on the site
    const [dir, form] = key.split('/'), get = u => fetch(ROOT + 'lessons/tests/' + u).then(r => { if (!r.ok) throw oops('load'); return r.json(); });
    const [d, own, pics] = await Promise.all([get(dir + '/items.json'), get('form-own.json'), get('form-pictures/pictures.json')]);
    return { own, pics, items: window.AwsajForms.papers(d)[form] };
  }
  const cases = a => [...new Set(a.flatMap(k => (/[a-z]/i.test(k) ? [k, k.toLowerCase(), k[0].toUpperCase() + k.slice(1)] : [k])))];
  function item(b, index) {
    const question = { required: false, grading: { pointValue: 1, correctAnswers: { answers: (b.type === 'text' ? cases(b.keys) : b.keys).map(value => ({ value })) } } };
    if (b.type === 'text') question.textQuestion = { paragraph: false }; else question.choiceQuestion = { type: b.type === 'many' ? 'CHECKBOX' : 'RADIO', options: b.options.map(value => ({ value })), shuffle: false };
    const q = { question }; if (b.image) q.image = { sourceUri: PICS + b.image, altText: (b.alt || 'Picture for question ' + b.n).slice(0, 400), properties: { alignment: 'LEFT' } };
    return { createItem: { item: { title: `${b.n}. ${b.q}`, questionItem: q }, location: { index } } };
  }

  async function make(key, title, say) {
    const signed = signIn(); say('Choose your school account in the Google window.'); await signed; say('Making the Form…');
    const { own, pics, items } = await questions(key), f = window.AwsajForms.form(items, own, pics); let id;
    try {
      const F = await call('POST', FORMS, { info: { title, documentTitle: title } }); id = F.formId;
      await call('POST', `${FORMS}/${id}:batchUpdate`, { requests: [
        { updateSettings: { settings: { quizSettings: { isQuiz: true }, emailCollectionType: 'VERIFIED' }, updateMask: 'quizSettings.isQuiz,emailCollectionType' } },
        { updateFormInfo: { info: { description: 'Look at each picture. To type a fraction: the top number, then /, then the bottom number.' }, updateMask: 'description' } }] });
      for (let i = 0; i < f.on.length; i += 10) { say(`Adding the questions… ${i} of ${f.on.length}`); await call('POST', `${FORMS}/${id}:batchUpdate`, { requests: f.on.slice(i, i + 10).map((b, k) => item(b, i + k)) }); }
      say('Opening it for students…');
      await call('POST', `${FORMS}/${id}:setPublishSettings`, { publishSettings: { publishState: { isPublished: true, isAcceptingResponses: true } } });
      // students with the link can answer; a school that does not allow that keeps it to its own accounts
      let who = 'link'; try { await call('POST', DRIVE + id + '/permissions', { type: 'anyone', view: 'published', role: 'reader' }); } catch (e) { who = 'school'; }
      return { id, who, edit: `https://docs.google.com/forms/d/${id}/edit`, view: F.responderUri || `https://docs.google.com/forms/d/${id}/viewform`, boxes: f.on.length, paper: f.paper };
    } catch (e) {
      if (id) await call('PATCH', DRIVE + id, { trashed: true }).catch(() => 0);   // half a Form is no use: put it in the bin
      throw e;
    }
  }
  const WHY = {
    popup: 'The browser stopped the Google window. Allow pop-ups for this site, then press Google Form again.', closed: 'The Google window was closed. Press Google Form to try again.', denied: 'Google needs your yes to make the Form. Press Google Form, then choose Allow.',
    blocked: 'Google did not allow this. Use your school account. If it still does not work, the school’s Google administrator may need to allow Elementary Math.', load: 'This could not open. Check the internet, then try again.', google: 'Google could not make the Form. Please try again.'
  };
  window.AwsajFormGoogle = { on, ready, make, why: e => WHY[e.code] || WHY.google };
})();
