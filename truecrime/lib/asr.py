# Hoert den fertigen Mix gegen (Spracherkennung), weil Claude Ton nicht selbst hoeren kann
import sherpa_onnx as so,soundfile as sf,json,glob
import os;d=os.environ['ASR_DIR']+'/small-'
r=so.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='de',num_threads=4)
import numpy as np;x,sr=sf.read("mix_mono.wav",dtype="float32")
for s in json.load(open('timeline.json'))['scenes']:
    q=r.create_stream();q.accept_waveform(sr,np.concatenate([x[int((s['caps'][0]['t0']-.1)*sr):int((s['caps'][-1]['t1']+.1)*sr)],np.zeros(sr,np.float32)]));r.decode_stream(q);print(s['id'],'|',q.result.text)
