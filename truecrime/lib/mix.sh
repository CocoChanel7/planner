V="aresample=44100,highpass=80,equalizer=f=170:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=3.5,acompressor=threshold=-22dB:ratio=3.5:makeup=2,loudnorm=I=-15:TP=-2,aresample=44100,pan=stereo|c0=c0|c1=c0"
ffmpeg -y -loglevel error -i voice.wav -af "$V" v.wav &
ffmpeg -y -loglevel error -i music.wav -af "loudnorm=I=-26:TP=-6,aresample=44100" m.wav &
ffmpeg -y -loglevel error -i fx.wav -af "volume=-6.3dB,aresample=44100" f.wav & wait
ffmpeg -y -loglevel error -i v.wav -i m.wav -i f.wav -filter_complex "[0]asplit=2[v][k];[1][2]amix=2:normalize=0[b];[b][k]sidechaincompress=threshold=0.05:ratio=2:attack=20:release=350[d];[v][d]amix=2:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=44100" mix.wav
for f in v m f mix; do echo $f $(ffmpeg -hide_banner -i $f.wav -af ebur128 -f null - 2>&1 | grep " I:" | tail -1); done
