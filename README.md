# Lembah Hijau — Nature 2D-in-3D

Scene nature 2D-in-3D realistis kartun, detail dan kompleks, dibuat baru dari nol
(tanpa skill lama). Blender + GitHub Actions.

Sungai berliku, air terjun dari tebing batu, jembatan kayu melengkung, pohon pinus
dan pohon berdaun lebar yang bergoyang, bukit hijau, gunung bersalju, awan bergerak,
burung terbang melintas, kupu-kupu, bunga berwarna, jamur, semak, rerumputan, dan batu.
Kamera orbit lambat kiri-kanan.

Video vertikal 1080x1920 (rasio 9:16), 30 fps, 10 detik (300 frame).
Cycles, 32 samples, exposure 0.75.

## Cara pakai

1. Edit `scene.py` kalau mau ubah scene.
2. Push ke GitHub. Workflow `Render 3D` jalan otomatis dan me-render
   5 frame (frame 1/75/150/225/300, 1080x1920, Cycles).
3. Unduh hasilnya di tab **Actions** → run yang selesai → **Artifacts** → `frames`.
4. Bisa juga jalan manual: tab **Actions** → **Render 3D** → **Run workflow**.

## Video 10 detik

Workflow `Render Video 10s` me-render 300 frame @ 30fps lalu encode jadi MP4
(1080x1920, h264). Jalankan manual dari tab **Actions** → **Render Video 10s** →
**Run workflow**. Hasilnya di **Artifacts** → `video-10s` (MP4) dan `frames-300`
(frame PNG cadangan). Perkiraan: satu frame 1080x1920 sekitar 20–45 detik di
GitHub, jadi video penuh sekitar 2–4 jam — masih di bawah batas 360 menit,
tapi jangan dijalankan berbarengan dengan preview.

## Render lokal (sebelum push)

```bash
./blender-4.5.0-linux-x64/blender -b --python scene.py
./blender-4.5.0-linux-x64/blender -b --python render_frames.py
```

Hasilnya ada di `frames/`. Butuh Blender 4.5.0 Linux x64.

## File

- `scene.py` — scene Blender (membangun `scene.blend`, 331+ objek).
- `render_frames.py` — merender 5 frame preview ke `frames/`.
- `render_video.py` — merender 300 frame video ke `frames/`.
- `.github/workflows/render.yml` — workflow GitHub Actions (preview 5 frame).
- `.github/workflows/render-video.yml` — workflow GitHub Actions (video 10 detik).
- `preview.gif` — preview 5 frame (hasil render lokal, revisi air terjun).
