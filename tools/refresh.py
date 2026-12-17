from pathlib import Path as P
import csv,json,tempfile,subprocess,shutil,os,datetime
os.chdir(P(__file__).resolve().parents[1])
base=P.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies'
skill=P.home()/'.codex/plugins/cache/openai-primary-runtime/spreadsheets/26.1130.10127/skills/spreadsheets/container_tools'
db={'Dashboard':['Đình và mục tiêu PTE Academic',['Chỉ số','Thi thật','Mốc cần đạt','Còn thiếu']]+[[v,'',62 if not i else 54,''] for i,v in enumerate('Overall Listening Reading Speaking Writing'.split())]}
for row in """Daily Study|Lịch học của Đình|06_Study_Plans/Daily_Study
Speaking|Read Aloud trên APEUni|01_Speaking/Speaking_Progress
Writing|Bài tập trong nhật ký Writing|02_Writing/Progress
Reading|Đọc hiểu trên APEUni|03_Reading/Progress
Listening|Nghe trên APEUni|04_Listening/Progress
Error Bank|Lỗi viết cần ôn|02_Writing/Grammar_Errors
Vocabulary|Từ vựng Read Aloud|05_Vocabulary/Vocabulary
Mock Tests|Bài luyện từng phần trên APEUni|07_Tests/APEUni_Mock/History
Pearson|Điểm chính thức của Đình|07_Tests/Test_History
Review Schedule|Lịch ôn đề xuất|05_Vocabulary/Review_Schedule""".splitlines():
 n,t,f=row.split('|')
 with open(f+'.csv',encoding='utf-8-sig') as h: db[n]=[t,*csv.reader(h)]
 assert all(len(x)==len(db[n][1]) for x in db[n][2:]),n
assert all(x.isdigit() for x in db['Pearson'][-1][2:])
dest=P('PTE_Tracker.xlsx')
with tempfile.TemporaryDirectory() as folder:
 p=P(folder)
 (p/'node_modules').symlink_to(base/'node/node_modules')
 (p/'tables.json').write_text(json.dumps(db))
 shutil.copy('tools/tracker.mjs',p)
 run=lambda *args:subprocess.run(args,cwd=p,check=True)
 run(base/'node/bin/node','tracker.mjs')
 py=base/'python/bin/python3'
 roles=['--middle']+sum([['--print-output',n] for n in db],[])
 args=sum([['--title',n+'!B2:'+chr(65+len(x[1]))+'2','--gutter',n+'!A'] for n,x in db.items()],[])
 run(py,skill/'set_default_font.py',dest,*roles)
 run(py,skill/'check_style.py',dest,*roles,*args)
 run(py,skill/'check_formulas.py',dest,'--direct-link','Dashboard!C6:C10')
 if os.getenv('PTE_PREVIEW'):
  from PIL import Image
  ims=[Image.open(p/f'{i}.png') for i in range(len(db))]
  pic=Image.new('RGB',(max(x.width for x in ims),sum(x.height for x in ims)),'white')
  y=0
  for x in ims:pic.paste(x,(0,y));y+=x.height
  pic.thumbnail((950,1650));pic.save(os.environ['PTE_PREVIEW'])
 if dest.exists():shutil.copy(dest,'99_Archive/Backups/'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f.xlsx'))
 shutil.copy(p/dest,dest)
P('tools/data.js').write_text('const db='+json.dumps(db,ensure_ascii=False)+';')
