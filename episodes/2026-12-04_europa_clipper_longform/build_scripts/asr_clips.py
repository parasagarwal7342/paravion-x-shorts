import subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small.en", compute_type="int8")
x = subprocess.run(["ffmpeg", "-v", "error", "-i", "final_video.mp4", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
a = np.frombuffer(x, np.float32); out = []
for s in range(0, 483, 25):
    seg = a[s * 16000:(s + 27) * 16000]
    segs, _ = m.transcribe(seg, condition_on_previous_text=False, language="en")
    out.append(f"[{s//60}:{s%60:02d}] " + " ".join(z.text.strip() for z in segs))
open("qa/voice_qa_clips.txt", "w").write("Whisper small.en on 27 s windows of the final mix (every 25 s):\n" + "\n".join(out) + "\n")
