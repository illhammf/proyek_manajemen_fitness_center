const pptxgen = require('pptxgenjs');
const { warnIfSlideHasOverlaps, warnIfSlideElementsOutOfBounds } = require('/home/oai/skills/slides/pptxgenjs_helpers');

const pptx = new pptxgen();
pptx.layout = 'LAYOUT_WIDE';
pptx.author = 'ChatGPT';
pptx.subject = 'Sistem Manajemen Fitness Center OOP';
pptx.title = 'Sistem Manajemen Fitness Center';
pptx.company = 'Project Bahasa Pemrograman';
pptx.lang = 'id-ID';
pptx.theme = {
  headFontFace: 'Aptos Display',
  bodyFontFace: 'Aptos',
  lang: 'id-ID'
};
pptx.defineLayout({ name: 'CUSTOM_WIDE', width: 13.333, height: 7.5 });
pptx.layout = 'CUSTOM_WIDE';

const C = {
  navy: '0B132B',
  blue: '1C2541',
  slate: '3A506B',
  teal: '5BC0BE',
  mint: '6FFFE9',
  white: 'FFFFFF',
  light: 'F8F9FA',
  gray: 'DCE3E8'
};

function title(slide, t, sub='') {
  slide.addText(t, {x:0.6, y:0.35, w:8.9, h:0.45, fontFace:'Aptos Display', fontSize:25, bold:true, color:C.navy, margin:0});
  if (sub) slide.addText(sub, {x:0.62, y:0.86, w:9.2, h:0.28, fontSize:11.5, color:C.slate, margin:0});
}
function pill(slide, text, x, y, w, color=C.teal) {
  slide.addShape(pptx.ShapeType.roundRect, {x, y, w, h:0.42, rectRadius:0.08, fill:{color}, line:{color}});
  slide.addText(text, {x:x+0.08, y:y+0.105, w:w-0.16, h:0.18, fontSize:10.5, bold:true, color:C.white, align:'center', margin:0});
}
function footer(slide, n) {
  slide.addText(`Sistem Manajemen Fitness Center | ${n}`, {x:0.6, y:7.12, w:4, h:0.2, fontSize:8.5, color:C.slate, margin:0});
}
function addBg(slide) {
  slide.background = { color: C.light };
  slide.addShape(pptx.ShapeType.rect, {x:0, y:0, w:13.333, h:0.12, fill:{color:C.teal}, line:{color:C.teal}});
}
function addCard(slide, x, y, w, h, head, body, accent=C.teal) {
  slide.addShape(pptx.ShapeType.roundRect, {x, y, w, h, rectRadius:0.12, fill:{color:C.white}, line:{color:C.gray, transparency:15}});
  slide.addShape(pptx.ShapeType.rect, {x, y, w:0.07, h, fill:{color:accent}, line:{color:accent}});
  slide.addText(head, {x:x+0.22, y:y+0.18, w:w-0.4, h:0.27, fontSize:13.5, bold:true, color:C.navy, margin:0});
  slide.addText(body, {x:x+0.22, y:y+0.58, w:w-0.4, h:h-0.75, fontSize:10.5, color:C.blue, fit:'shrink', valign:'top', breakLine:false, margin:0.02});
}
function checks(slide) {
  warnIfSlideHasOverlaps(slide, pptx, { muteContainment: true, ignoreDecorativeShapes: true });
  warnIfSlideElementsOutOfBounds(slide, pptx);
}

// 1 title
{
  const s = pptx.addSlide();
  s.background = {color:C.navy};
  s.addShape(pptx.ShapeType.arc, {x:9.25, y:0.15, w:3.75, h:3.75, line:{color:C.teal, transparency:100}, fill:{color:C.teal}});
  s.addShape(pptx.ShapeType.arc, {x:0.25, y:5.72, w:1.2, h:1.2, line:{color:C.mint, transparency:100}, fill:{color:C.mint}});
  s.addText('Sistem Manajemen\nFitness Center', {x:0.7, y:1.2, w:7.7, h:1.55, fontFace:'Aptos Display', fontSize:40, bold:true, color:C.white, margin:0, breakLine:false});
  s.addText('Proyek akhir Python berbasis Object-Oriented Programming', {x:0.75, y:3.0, w:7.2, h:0.32, fontSize:15, color:C.mint, margin:0});
  pill(s, 'Class - Object - Inheritance - Encapsulation - Polymorphism - Composition', 0.75, 3.65, 6.5, C.slate);
  s.addText('Kelompok: isi nama kelompok di sini', {x:2.0, y:6.65, w:5.8, h:0.25, fontSize:10.5, color:C.white, margin:0});
  checks(s);
}

// 2 background
{
  const s = pptx.addSlide(); addBg(s); title(s, 'Latar Belakang', 'Masalah pencatatan fitness center dapat dimodelkan sebagai kumpulan objek yang saling berhubungan.');
  addCard(s, 0.65, 1.55, 3.75, 3.0, 'Masalah', 'Data member, trainer, jadwal, paket, dan pembayaran sering tersebar. Hal ini membuat pencarian data lambat dan rawan kesalahan.', C.teal);
  addCard(s, 4.85, 1.55, 3.75, 3.0, 'Solusi', 'Sistem terminal Python menyimpan data secara rapi, menyediakan fitur CRUD, pencarian, filter status, dan laporan.', C.slate);
  addCard(s, 9.05, 1.55, 3.55, 3.0, 'Pendekatan', 'Object-Oriented Programming digunakan karena setiap entitas memiliki atribut, method, dan relasi yang jelas.', C.blue);
  pill(s, 'Tujuan: aplikasi sederhana, mudah didemo, dan menunjukkan konsep OOP secara eksplisit.', 2.0, 5.45, 9.25, C.teal);
  footer(s, 2); checks(s);
}

// 3 needs
{
  const s = pptx.addSlide(); addBg(s); title(s, 'Analisis Kebutuhan', 'Kebutuhan disusun dari aktivitas umum pengelolaan pusat kebugaran.');
  const items = [['Member', 'Tambah, cari, ubah status, hapus'], ['Trainer', 'Spesialisasi dan tarif sesi'], ['Paket', 'Durasi, harga, fasilitas, diskon'], ['Jadwal', 'Member, trainer, paket, tanggal, status'], ['Pembayaran', 'Metode, jumlah, status, pendapatan'], ['Laporan', 'Output TXT dan CSV']];
  let y = 1.45;
  items.forEach((it, i) => {
    const x = i % 2 === 0 ? 0.85 : 6.9;
    if (i % 2 === 0 && i > 0) y += 1.05;
    s.addText(it[0], {x, y, w:1.35, h:0.25, fontSize:13, bold:true, color:C.navy, margin:0});
    s.addText(it[1], {x:x+1.55, y, w:4.15, h:0.25, fontSize:12, color:C.blue, margin:0});
    s.addShape(pptx.ShapeType.line, {x:x, y:y+0.38, w:5.5, h:0, line:{color:C.gray, width:1}});
  });
  footer(s, 3); checks(s);
}

// 4 classes
{
  const s = pptx.addSlide(); addBg(s); title(s, 'Perancangan Class', 'Class utama dibuat mengikuti entitas pada studi kasus fitness center.');
  const classes = ['Person', 'Member', 'Trainer', 'PaketLatihan', 'Jadwal', 'Pembayaran', 'FitnessCenter', 'JsonStorage', 'ReportGenerator'];
  classes.forEach((name, i) => {
    const x = 0.7 + (i % 3) * 4.2;
    const y = 1.45 + Math.floor(i / 3) * 1.35;
    addCard(s, x, y, 3.55, 0.92, name, i < 3 ? 'Entitas manusia dan turunan.' : i < 6 ? 'Entitas proses layanan fitness.' : 'Service pendukung aplikasi.', i % 3 === 0 ? C.teal : i % 3 === 1 ? C.slate : C.blue);
  });
  footer(s, 4); checks(s);
}

// 5 OOP implementation
{
  const s = pptx.addSlide(); addBg(s); title(s, 'Implementasi OOP', 'Konsep OOP ditunjukkan secara langsung pada struktur source code.');
  addCard(s, 0.75, 1.35, 5.75, 1.05, 'Inheritance', 'Member dan Trainer mewarisi Person.', C.teal);
  addCard(s, 6.85, 1.35, 5.75, 1.05, 'Encapsulation', 'Atribut private memakai __ dan diakses melalui getter-setter.', C.slate);
  addCard(s, 0.75, 2.8, 5.75, 1.05, 'Polymorphism', 'get_role() dan get_info() dioverride pada class turunan.', C.blue);
  addCard(s, 6.85, 2.8, 5.75, 1.05, 'Composition', 'FitnessCenter memiliki koleksi objek Member, Trainer, Paket, Jadwal, Pembayaran.', C.teal);
  addCard(s, 2.85, 4.32, 7.65, 0.95, 'Constructor dan Method', 'Setiap class memakai __init__(). Total method lebih dari 20 untuk mendukung operasi aplikasi.', C.slate);
  footer(s, 5); checks(s);
}

// 6 workflow
{
  const s = pptx.addSlide(); addBg(s); title(s, 'Alur Kerja Aplikasi', 'Aplikasi berjalan melalui menu terminal dan menyimpan data ke JSON.');
  const steps = ['Input pengguna', 'Object dibuat', 'Dikelola FitnessCenter', 'Disimpan JSON', 'Laporan dibuat'];
  steps.forEach((step, i) => {
    const x = 0.7 + i * 2.45;
    s.addShape(pptx.ShapeType.roundRect, {x, y:2.0, w:1.85, h:0.8, rectRadius:0.12, fill:{color: i%2===0 ? C.teal : C.slate}, line:{color: i%2===0 ? C.teal : C.slate}});
    s.addText(step, {x:x+0.1, y:2.24, w:1.65, h:0.25, fontSize:11, bold:true, color:C.white, align:'center', margin:0});
    if (i < steps.length - 1) s.addShape(pptx.ShapeType.line, {x:x+1.93, y:2.4, w:0.42, h:0, line:{color:C.navy, width:1.5, beginArrowType:'none', endArrowType:'triangle'}});
  });
  addCard(s, 1.1, 4.25, 10.9, 1.05, 'Demo yang disarankan', 'Lihat data awal, tambah member, tambah jadwal, catat pembayaran, tampilkan polymorphism, lalu buat laporan.', C.blue);
  footer(s, 6); checks(s);
}

// 7 testing
{
  const s = pptx.addSlide(); addBg(s); title(s, 'Pengujian', 'Pengujian otomatis memastikan fungsi utama berjalan sebelum demo.');
  const tests = ['Tambah data dasar', 'Composition jadwal', 'Pembayaran dan pendapatan', 'Polymorphism', 'Simpan, muat, dan laporan'];
  tests.forEach((t, i) => {
    s.addText(`${i+1}`, {x:1.0, y:1.55+i*0.75, w:0.35, h:0.28, fontSize:13, bold:true, color:C.teal, margin:0});
    s.addText(t, {x:1.55, y:1.55+i*0.75, w:6.2, h:0.28, fontSize:13, color:C.navy, margin:0});
  });
  addCard(s, 8.1, 1.55, 3.8, 2.2, 'Command', 'python tests/test_fitness.py\n\nOutput: Semua 5 skenario pengujian berhasil.', C.teal);
  footer(s, 7); checks(s);
}

// 8 conclusion
{
  const s = pptx.addSlide(); addBg(s); title(s, 'Kesimpulan', 'Sistem memenuhi rubrik implementasi OOP dan siap digunakan untuk demo.');
  addCard(s, 0.85, 1.45, 3.55, 2.9, 'Kelengkapan', 'Source code, laporan PDF, manual book, slide, poster, dan testing tersedia dalam satu folder proyek.', C.teal);
  addCard(s, 4.9, 1.45, 3.55, 2.9, 'Kekuatan', 'Relasi antarclass jelas. Konsep OOP dapat dijelaskan langsung dari source code.', C.slate);
  addCard(s, 8.95, 1.45, 3.55, 2.9, 'Pengembangan', 'Dapat ditambah login, database SQLite, GUI, dan fitur cetak invoice.', C.blue);
  pill(s, 'Terima kasih', 5.15, 5.45, 3.0, C.teal);
  footer(s, 8); checks(s);
}

pptx.writeFile({ fileName: '/mnt/data/Sistem_Manajemen_Fitness_Center_OOP/docs/Slide_Presentasi_Fitness_Center.pptx' });
