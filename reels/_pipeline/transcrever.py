import sys, json, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[1], device='cpu', compute_type='int8', cpu_threads=4)
w=wave.open(sys.argv[2]); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
segs,_=m.transcribe(a,language='pt',word_timestamps=True,vad_filter=True,beam_size=5,condition_on_previous_text=False)
out=[]
for s in segs:
    out.append({'start':s.start,'end':s.end,'text':s.text,'words':[{'s':x.start,'e':x.end,'w':x.word} for x in s.words]})
    print(f"[{s.start:7.1f}-{s.end:7.1f}]{s.text}",flush=True)
json.dump(out,open(sys.argv[3],'w'),ensure_ascii=False)
