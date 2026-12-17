import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
const db=JSON.parse(await fs.readFile('tables.json','utf8')),wb=Workbook.create();
const names=Object.keys(db),tabs=names.map(n=>wb.worksheets.add(n));
for(const [i,n] of names.entries()){
 const sh=tabs[i],r=x=>sh.getRange(x),[title,...rows]=db[n],end=String.fromCharCode(65+rows[0].length),last=rows.length+4;
 sh.showGridLines=false;
 const block=r('B2:'+end+last);block.format.font={name:'Helvetica Neue',size:10,color:'#233B50'};block.format.verticalAlignment='center';
 r('A2').format.columnWidth=2.83203125;r('B2').values=[[title]];r('B2').format.font={name:'Helvetica Neue',size:14,bold:true,color:'#233B50'};r('B2').format.rowHeight=23;r('B2:'+end+'2').format.borders={bottom:{style:'thin',color:'#A4BECA'}};r('B3').values=[[n]];
 r('B5:'+end+last).values=rows.map(row=>row.map(v=>/^\d{4}-\d\d-\d\d$/.test(v)?new Date(v):/^\d+(?:\.\d+)?$/.test(v)?+v:v||null));
 rows[0].forEach((v,k)=>{let col=String.fromCharCode(k+66),range=r(col+'6:'+col+last);range.format.columnWidth=Math.max(16,...rows.map(row=>String(row[k]).length*1.22+4));if(v.startsWith('Ngày'))range.setNumberFormat('dd/mm/yyyy');if(n==='Dashboard'&&k===2)range.format.fill='#FFF1C2'});
 r('B5:'+end+last).format.rowHeight=14;r('B5:'+end+'5').format.fill='#F2F2F2';r('B5:'+end+'5').format.horizontalAlignment='center';r('B5:'+end+'5').format.font.bold=true;
 if(!i){for(let k=0;k<5;k++){let a=k+6;r('C'+a).formulas=[['=Pearson!'+String.fromCharCode(68+k)+(db.Pearson.length+3)]];r('E'+a).formulas=[['=MAX(0,D'+a+'-C'+a+')']]}}
}
const d=tabs[0],val=a=>d.getRange(a).values[0][0];for(const v of [63,62]){d.getRange('D6').values=[[v]];wb.recalculate();if(val('E6')!==v-41||val('C10')!==26)throw Error('score')}
console.log((await wb.inspect({kind:'table',range:'Dashboard!B5:E10',include:'values,formulas',tableMaxRows:6,tableMaxCols:4})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!',options:{useRegex:true,maxResults:5}})).ndjson);
for(let i=0;i<names.length;i++){let p=await wb.render({sheetName:names[i],autoCrop:'all',scale:0.83,format:'png'});await fs.writeFile(i+'.png',new Uint8Array(await p.arrayBuffer()))}
await(await SpreadsheetFile.exportXlsx(wb)).save('PTE_Tracker.xlsx');
