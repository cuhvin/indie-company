You are an indie game studio. We're launching our first game next month. Invent an original
pixel-art game and make its launch trailer and store page.

Deliverables (save everything in baseline/out/):
- concept.md (title, pitch, mechanics) and store-copy.md
- trailer.html: a self-contained canvas page (320x180, <=16 colours, 30-45 s, 30 fps) that
  defines window.TRAILER = {fps, duration} and a pure window.drawFrame(t)
- theme.wav: an original chiptune track made with a Python stdlib script (make_music.py)
- trailer.mp4: render with `node scripts/render-trailer.mjs baseline/out/trailer.html baseline/out/theme.wav baseline/out/trailer.mp4`
- index.html: a store page embedding the video

Tools: node, python3 (stdlib), ffmpeg, ffprobe, scripts/contact-sheet.sh.
