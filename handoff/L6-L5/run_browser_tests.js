// Runs the L6 + L5 browser tests on this checkout and prints one line per test.
// Usage, from the repo root:  node handoff/L6-L5/run_browser_tests.js [path to a folder with node_modules/playwright]
// The tools folder defaults to awsaj-test-tools in your home folder (see the setup lines in STATUS).
// It serves the repo on port 8977 with Python, runs each test, then stops the server.
const { spawn, spawnSync } = require('child_process');
const path = require('path'), os = require('os'), fs = require('fs');
const ROOT = path.resolve(__dirname, '../..');
const TOOLS = path.resolve(process.argv[2] || path.join(os.homedir(), 'awsaj-test-tools'));
const NM = path.join(TOOLS, 'node_modules');
if (!fs.existsSync(path.join(NM, 'playwright'))) { console.log('Playwright not found in ' + NM + '. Run the setup lines first.'); process.exit(2); }
const PORT = '8977', T = 'lessons/_kit/handoff/team/tests/';
const TESTS = ['cpa_test.js', 'probsteps_test.js', 'probsteps2_test.js', 'probsteps3_test.js', 'probsteps_fractions_test.js',
  'probsteps_guidefit_test.js', 'rounding_steps_test.js', 'steps_write_test.js'];
const py = spawnSync(process.platform === 'win32' ? 'python' : 'python3', ['--version']).status === 0 ? (process.platform === 'win32' ? 'python' : 'python3') : 'python';
const server = spawn(py, ['-m', 'http.server', PORT], { cwd: ROOT, stdio: 'ignore' });
const env = Object.assign({}, process.env, { NODE_PATH: NM });
setTimeout(() => {
  const summary = [];
  for (const t of TESTS) {
    process.stdout.write('Running ' + t + ' ...\n');
    const r = spawnSync(process.execPath, [T + t, PORT], { cwd: ROOT, env, encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
    const out = (r.stdout || '') + (r.stderr || '');
    const fails = out.split('\n').filter(l => /FAIL/.test(l));
    fails.slice(0, 15).forEach(l => console.log('   ' + l.trim()));
    if (fails.length > 15) console.log('   ... and ' + (fails.length - 15) + ' more FAIL lines');
    const lines = out.trim().split('\n');
    let last = lines.filter(l => /\d+ passed|\d+\s*\/\s*\d+|passes|fails/i.test(l)).pop();
    if (!last) { const e = lines.find(l => /Error|doesn't exist|Cannot find/.test(l)) || lines.pop() || ''; last = 'DID NOT RUN: ' + e.trim().slice(0, 160); }
    if (/Executable doesn't exist|install/i.test(last)) last += '  (run the setup line: npx playwright install chromium)';
    summary.push(t.replace('.js', '') + ': ' + last.trim());
  }
  server.kill();
  console.log('\nSummary');
  summary.forEach(s => console.log('  ' + s));
}, 2000);
