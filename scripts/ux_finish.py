import pathlib, sys

p = pathlib.Path('src/template.html')
s = p.read_text(encoding='utf-8')
if 'qTotal' in s and 'rekapEmpty' in s:
    print('already applied')
    sys.exit(0)


def rep(old, new):
    global s
    assert s.count(old) == 1, ('pattern count', s.count(old), old[:70])
    s = s.replace(old, new)


rep('''  <div class="card">
    <h2>Masalahnya muncul terus?</h2>''', '''  <details class="card">
    <summary><b>Kalau masalahnya muncul terus, atau delegasinya macet</b></summary>
    <h3 style="margin-top:14px">Masalahnya muncul terus?</h3>''')

rep('''    <div class="flowrow"><span class="node">Sebabnya dari pasar</span><span>→</span><span class="node" style="border-color:var(--str)">Tanda arah usaha perlu dicek</span></div>
  </div>

  <div class="card">
    <h2>Sejauh mana delegasinya?</h2>''', '''    <div class="flowrow"><span class="node">Sebabnya dari pasar</span><span>→</span><span class="node" style="border-color:var(--str)">Tanda arah usaha perlu dicek</span></div>
    <h3 style="margin-top:18px">Sejauh mana delegasinya?</h3>''')

rep('''      <tr><td><b>Sudah siap</b></td><td>Bilang <i>"your call"</i>, lalu lihat hasilnya. Salah sedikit tidak apa-apa, jadi bahan belajar. Kecuali keputusan yang susah dibalikin.</td></tr>
    </table>
  </div>''', '''      <tr><td><b>Sudah siap</b></td><td>Bilang <i>"your call"</i>, lalu lihat hasilnya. Salah sedikit tidak apa-apa, jadi bahan belajar. Kecuali keputusan yang susah dibalikin.</td></tr>
    </table>
  </details>''')

rep('''    <select id="fInd"><option value="">Semua industri</option></select>''', '''    <select id="fInd" aria-label="Filter industri"><option value="">Semua industri</option></select>''')
rep('''    <select id="fSize"><option value="">Semua ukuran</option>''', '''    <select id="fSize" aria-label="Filter ukuran usaha"><option value="">Semua ukuran</option>''')
rep('''    <select id="fMode"><option value="new">Belum dikerjakan</option>''', '''    <select id="fMode" aria-label="Filter status kasus"><option value="new">Belum dikerjakan</option>''')
rep('''<textarea id="aText" maxlength="400" placeholder="''', '''<textarea id="aText" maxlength="400" aria-label="Masalahnya" placeholder="''')
rep('''<input type="number" id="aHours" min="0" max="80" step="0.5" placeholder="''', '''<input type="number" id="aHours" min="0" max="80" step="0.5" aria-label="Jam per minggu" placeholder="''')
rep('''.lvmap .mt{font-size:12px;fill:var(--muted)}''', '''.lvmap .mt{font-size:11px;fill:var(--muted)}''')

rep('''const MAP_XT=['Satu tim','Antarbagian','Grup & pasar'];
const MAP_YT=['Mingguan','Bulanan','Tahunan'];''', '''const MAP_XT=['Satu tim','Beberapa bagian','Grup & pasar'];
const MAP_YT=['Hari–minggu','Beberapa bulan','Bertahun-tahun'];''')

rep('''  MAP_XT.forEach((t,i)=>g+=`<text x="${mx(i)+MW/2}" y="${my_(0)+18}" class="mt" text-anchor="middle">${t}</text>`);''', '''  const XA=['start','middle','end'], XX=[4,MW/2,0];
  MAP_XT.forEach((t,i)=>g+=`<text x="${mx(i)+XX[i]}" y="${my_(0)+18}" class="mt" text-anchor="${XA[i]}">${t}</text>`);''')

rep('''  const done = Object.keys(hist).length;
  document.getElementById('prog').textContent = `${done}/${CASES.length} kasus dikerjakan · ${queue.length} di antrean`;''', '''  const done = Object.keys(hist).length;
  const TGT = 10;
  document.getElementById('prog').textContent = `${done} kasus dikerjakan · target kecil ${Math.min(done,TGT)}/${TGT}${done>=TGT?' ✓':''} · ${queue.length} di antrean`;
  const fill = document.getElementById('hprogFill'); if(fill) fill.style.width = Math.min(done/TGT,1)*100 + '%';''')

rep('''let queue = [], cur = null, ans = {}, checked = false;''', '''let queue = [], cur = null, ans = {}, checked = false, qTotal = 0;''')
rep('''  ));
  nextCase();''', '''  ));
  qTotal = queue.length;
  nextCase();''')

rep('''  if(!cur){
    document.getElementById('chips').innerHTML='';
    document.getElementById('scen').innerHTML='Tidak ada kasus untuk filter ini. Ganti filter atau pilih <b>Semua kasus</b>.';
    card.querySelectorAll('.qrow,.derived,.actions').forEach(e=>e.style.display='none');
    return;
  }''', '''  if(!cur){
    document.getElementById('chips').innerHTML='';
    card.querySelectorAll('.qrow,.derived,.actions').forEach(e=>e.style.display='none');
    if(qTotal>0){
      const ids=Object.keys(hist).filter(id=>CASES[id-1]);
      const n=ids.length, ok=ids.filter(id=>hist[id].allOk).length;
      const pct=n?Math.round(ok/n*100):0;
      document.getElementById('scen').innerHTML=`<b>Sesi selesai. Kamu mengerjakan ${qTotal} kasus di sesi ini.</b>`
        +`<div class="small muted" style="margin:6px 0 12px">Total ${n} kasus pernah dikerjakan, ${ok} tepat level dan tindakan (${pct}%).</div>`
        +`<div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn primary" data-go="rekap">Lihat rekap</button><button class="btn" id="againBtn">Mulai sesi baru</button></div>`;
      document.getElementById('againBtn').onclick=buildQueue;
    } else {
      document.getElementById('scen').innerHTML='Tidak ada kasus untuk filter ini. Ganti filter atau pilih <b>Semua kasus</b>';
    }
    return;
  }''')

rep('''function renderStats(){
  const ids=Object.keys(hist).filter(id=>CASES[id-1]);
  const n=ids.length;''', '''function renderStats(){
  const ids=Object.keys(hist).filter(id=>CASES[id-1]);
  const n=ids.length;
  const empty=document.getElementById('rekapEmpty');
  if(empty) empty.style.display = n ? 'none' : '';
  document.querySelectorAll('#rekap .rCard, #stats, #reset').forEach(e=>e.style.display = n ? '' : 'none');''')

rep('''  const list=document.getElementById('aList');
  if(!items.length){ list.innerHTML='<p class="muted small">Belum ada masalah.</p>'; }''', '''  const list=document.getElementById('aList');
  document.getElementById('aSumCard').style.display = items.length ? '' : 'none';
  document.getElementById('aPickCard').style.display = items.length ? '' : 'none';
  document.getElementById('aReset').style.display = items.length ? '' : 'none';
  if(!items.length){ list.innerHTML='<p class="muted small">Belum ada masalah. Isi form di atas untuk mulai menilai.</p>'; }''')

rep('''  <div class="stats" id="stats"></div>
  <div class="card">
    <h3>Pertanyaan mana yang paling sering benar?</h3>
    <div id="perParam"></div>
  </div>
  <div class="card">
    <h3>Kebiasaanmu</h3>
    <div id="bias"></div>
  </div>
  <div class="card">
    <h3>Benar per level</h3>
    <div id="perLevel"></div>
  </div>''', '''  <div class="card" id="rekapEmpty" style="display:none">
    <h2>Belum ada riwayat latihan</h2>
    <p class="muted" style="margin:0 0 14px">Kerjakan beberapa kasus dulu. Setelah itu di sini muncul ketepatanmu, kebiasaan menilai, dan level yang paling sering tepat.</p>
    <button class="btn primary" data-go="latihan">Mulai latihan →</button>
  </div>
  <div class="stats" id="stats"></div>
  <div class="card rCard">
    <h3>Pertanyaan mana yang paling sering benar?</h3>
    <div id="perParam"></div>
  </div>
  <div class="card rCard">
    <h3>Kebiasaanmu</h3>
    <div id="bias"></div>
  </div>
  <div class="card rCard">
    <h3>Benar per level</h3>
    <div id="perLevel"></div>
  </div>''')

p.write_text(s, encoding='utf-8')
print('patched')
