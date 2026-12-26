const paper = id => (PAPER[id] ? PAPER[id]() : FLAT[id].draw(FLAT[id].dur));
const svg = (inner, cls = '') => `<svg class="${cls}" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">${inner}</svg>`;
window.AwsajWordPics = { FLAT, PAPER, paper, svg, W, H, C, ez, lerp, text, arrow, poly };
})();
