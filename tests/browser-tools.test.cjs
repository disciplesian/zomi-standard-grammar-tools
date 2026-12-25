const test=require('node:test');
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const vm=require('node:vm');
const html=readFileSync('docs/index.html','utf8');
const moduleBox={exports:{}};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{module:moduleBox,URL});
const {parseCSV,checkCSV,textInfo,buildCitation,fields}=moduleBox.exports;
test('quoted CSV and CRLF',()=>assert.equal(JSON.stringify(parseCSV('a,"b,c"\r\n1,2')),JSON.stringify([['a','b,c'],['1','2']])));
test('unclosed quote rejected',()=>assert.throws(()=>parseCSV('a,"unterminated')));
test('synthetic preview accepted structurally',()=>assert.equal(checkCSV(fields.join(',')+'\n001,syntax,Synthetic fixture,Not a linguistic example,draft,synthetic-test-only,2026-01-01,synthetic,synthetic-1,unknown,unassigned,unknown').rows.length,1));
test('header without records rejected',()=>assert(checkCSV(fields.join(',')).errors.length));
test('wrong header rejected',()=>assert(checkCSV('wrong,header\n1,2').errors.length));
test('NFC derivative preserves meaning of combining sequence',()=>assert.equal(textInfo('e\u0301').nfc,'é'));
test('citation',()=>assert.match(buildCitation('ZRI','Tools','2026','1.0','https://example.org'),/ZRI/));
test('nonweb link rejected',()=>assert.throws(()=>buildCitation('ZRI','Tools','2026','1.0','javascript:alert(1)')));

const {lexicalRows,searchLex,errorsMetric}=moduleBox.exports;
test('dictionary exact and prefix search',()=>{const rows=lexicalRows('id,english,zomi,part_of_speech\na,synthetic,test,noun\nb,synthetic fixture,test2,verb');assert.equal(searchLex(rows,'synthetic').length,2);assert.equal(searchLex(rows,'test')[0][0],'a')});
test('dictionary invalid header rejected',()=>assert.throws(()=>lexicalRows('bad')));
test('single example WER',()=>assert.equal(errorsMetric('one two','one').wer,.5));
test('single example CER',()=>assert.equal(errorsMetric('one two','one').cer,4/7));
test('empty reference rejected',()=>assert.throws(()=>errorsMetric('','prediction')));

test('public toolkit contains only synthetic dictionary fixtures and no dataset import or download',()=>{assert.ok(html.includes('fixture-1,fixture,demo-token,synthetic'));assert.ok(html.includes('Zomi Language, LLC'));assert.ok(!html.includes('fetch("./dictionary.csv")'));assert.ok(!html.includes('id="lexfile"'));assert.ok(!html.includes('huggingface.co/datasets/'));assert.ok(!html.includes('Loading authorized dictionary'));});
