<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Form Peminjaman Alat Laboratorium</title>
  <style>
    :root {
      /* Palet earth tone */
      --bg: #f5f2e7;        /* krem lembut */
      --card: #fffaf3;      /* ivory hangat */
      --text: #3e2f1c;      /* coklat tua */
      --muted: #7a6f5d;     /* coklat abu */
      --primary: #a97155;   /* terracotta/coklat bata */
      --danger: #b23a48;    /* merah tanah */
      --success: #4a7c59;   /* hijau lumut */
      --border: #d9cbb3;    /* beige */
    }
    * { box-sizing: border-box; }
    body {
      margin: 0; background: var(--bg); color: var(--text);
      font-family: "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }
    .container { max-width: 960px; margin: 24px auto; padding: 0 16px; }
    .card {
      background: var(--card); border: 1px solid var(--border); border-radius: 12px;
      box-shadow: 0 2px 8px rgba(62,47,28,.1); padding: 20px; margin-bottom: 16px;
    }
    h1, h2, h3 { margin: 0 0 12px 0; }
    h1 { font-size: 24px; color: var(--primary); }
    h2 { font-size: 20px; color: var(--primary); }
    p { margin: 8px 0; color: var(--muted); }
    label { display: block; margin-bottom: 6px; font-weight: 600; }
    input[type="text"], input[type="date"], select {
      width: 100%; padding: 10px; border: 1px solid var(--border); border-radius: 8px;
      outline: none; font-size: 14px; background: #fff;
    }
    .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
    .btn {
      display: inline-flex; align-items: center; justify-content: center;
      padding: 10px 16px; border-radius: 10px; border: 1px solid transparent; cursor: pointer;
      font-weight: 600; transition: transform .02s ease, box-shadow .15s ease;
    }
    .btn:hover { box-shadow: 0 4px 14px rgba(62,47,28,.15); }
    .btn:active { transform: translateY(1px); }
    .btn-primary { background: var(--primary); color: #fff; }
    .btn-danger { background: var(--danger); color: #fff; }
    .btn-outline { background: #fff; color: var(--text); border-color: var(--border); }
    .badge {
      display: inline-block; padding: 4px 8px; border-radius: 999px; font-size: 12px;
      background: #ede3d2; color: var(--text); border: 1px solid var(--border);
    }
    .hero-text { font-size: 18px; font-weight: 800; text-align: center; margin: 16px 0; color: var(--primary); }
    .checkmark { border-color: var(--success); }
    .success-text { color: var(--success); }
  </style>
</head>
<body>
  <div class="container">
    <div class="card">
      <h1>Form Peminjaman Alat Laboratorium</h1>
      <p>Isi data berikut sebelum memilih alat.</p>
      <!-- Form identitas -->
      <div class="grid">
        <div>
          <label for="nama">Nama</label>
          <input id="nama" type="text" placeholder="Nama lengkap" />
        </div>
        <div>
          <label for="kelompok">Kelompok</label>
          <input id="kelompok" type="text" placeholder="Kelompok/Tim" />
        </div>
        <div>
          <label for="tanggal">Tanggal</label>
          <input id="tanggal" type="date" />
        </div>
        <div>
          <label for="judul">Judul praktik</label>
          <input id="judul" type="text" placeholder="Judul praktik" />
        </div>
        <div>
          <label for="matkul">Mata kuliah</label>
          <input id="matkul" type="text" placeholder="Mata kuliah" />
        </div>
      </div>
      <div style="margin-top:12px;">
        <button class="btn btn-primary">Lanjutkan</button>
      </div>
    </div>
  </div>
</body>
</html>
