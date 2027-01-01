const fs=require('fs'),assert=require('node:assert/strict')
const src=fs.readFileSync(require('node:path').join(__dirname,'../js/app.src.js'),'utf8')
const format=Function('escapeHtml',src.slice(src.indexOf('  function formatMathGroups'),src.indexOf('  function renderMathJax'))+'\nreturn formatMath')(s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;'))
const rad=s=>'&radic;<span style="text-decoration:overline;padding-left:1px;">'+s+'</span>'
const cases=[
 ['2^3x','2<sup>3</sup>x'],
 ['√(s(s−a)(s−b)(s−c))',rad('s(s−a)(s−b)(s−c)')],['sqrt(9) + √(x)',rad('9')+' + '+rad('x')],['√(√(16))',rad(rad('16'))],['√((3+4)^2)',rad('(3+4)<sup>2</sup>')],['a^(x(y+1))','a<sup>x(y+1)</sup>'],['a^{b^{2}}','a<sup>b<sup>2</sup></sup>'],['x_{i+1}','x<sub>i+1</sub>'],['H_2O','H<sub>2</sub>O'],['x_1_2','x<sub>1</sub><sub>2</sub>'],['___ৰ সৈতে','___ৰ সৈতে'],['___A','___A'],['অসম ___।','অসম ___।'],['√(x(1)','√(x(1)'],['x^2 + y^2','x<sup>2</sup> + y<sup>2</sup>'],['√(<x>)',rad('&lt;x&gt;')],['$x^2$','$x^2$'],['x <= 7','x &le; 7'],['(6050/5000)^(1/2)','(6050/5000)<sup>1/2</sup>'],['3^{1/2} + √(a(b+c))','3<sup>1/2</sup> + '+rad('a(b+c)')]]
for(const [raw,expected] of cases)assert.equal(format(raw),expected,raw)
console.log(cases.length,'pass')
