/* Student-data guard for the tracker Worker (awsaj-math-tracker-api), HANDOFF_STREAMS 4.5.
   The tracker keeps feedback and "taught" marks only. It must never hold student data, so any JSON body with a field
   named student, name, id or score (any letter case, at any depth, inside objects or arrays) is refused with 400.
   Use at the top of the Worker's fetch handler, before any route:
     const refused = await refuseStudentFields(request); if (refused) return refused;
   Field VALUES are not inspected (a teacher's note may say "student"); only field NAMES. */
const FORBIDDEN = new Set(['student', 'name', 'id', 'score']);

function findStudentField(v, path = '') {
  if (Array.isArray(v)) {
    for (let i = 0; i < v.length; i++) { const p = findStudentField(v[i], `${path}[${i}]`); if (p) return p; }
    return null;
  }
  if (v && typeof v === 'object') {
    for (const k of Object.keys(v)) {
      const here = path ? `${path}.${k}` : k;
      if (FORBIDDEN.has(k.toLowerCase())) return here;
      const p = findStudentField(v[k], here); if (p) return p;
    }
  }
  return null;
}

async function refuseStudentFields(request, headers = {}) {
  if (!['POST', 'PUT', 'PATCH'].includes(request.method)) return null;
  const type = request.headers.get('content-type') || '';
  const text = await request.clone().text();
  if (!text) return null;
  let body;
  try { body = JSON.parse(text); } catch (e) {
    if (/json/i.test(type)) return new Response(JSON.stringify({ error: 'invalid JSON' }), { status: 400, headers: { ...headers, 'content-type': 'application/json' } });
    return null;
  }
  const bad = findStudentField(body);
  if (!bad) return null;
  return new Response(JSON.stringify({ error: `refused: the tracker holds no student data (field "${bad}")` }),
    { status: 400, headers: { ...headers, 'content-type': 'application/json' } });
}

export { FORBIDDEN, findStudentField, refuseStudentFields };
