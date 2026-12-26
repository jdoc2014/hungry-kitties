# Cuts the cat voices from CC0 Freesound recordings (copies from github.com/karolpiczak/ESC-50, audio/).
# usage: meows.py folder-with-wavs out-folder      speed above 1 makes a smaller, higher cat
import subprocess as sp,sys,re,os
V={'a':('4-120160-A',0,.92,1.4),'b':('5-177614-A',.33,.5,1.4),'c':('2-110011-A',0,1.12,1.08),'d':('5-214759-A',0,.84,1.22),
   'e':('2-110010-A',0,.6,1.33),'f':('5-214759-B',2.40,.84,1.0),'g':('5-214759-B',.10,.76,1.3),'h':('4-133047-C',0,.72,1.55)}
src,out=sys.argv[1:3];os.makedirs(out,exist_ok=True)
def ff(*a): return sp.run(['ffmpeg','-nostdin','-y','-hide_banner',*a],stderr=sp.PIPE,text=True,check=True).stderr
for k,(f,at,d,r) in V.items():
    n=d/r;w=f'{out}/{k}.wav'
    ff('-ss',str(at),'-t',str(d),'-i',f'{src}/{f}.wav','-af',f'highpass=f=180,asetrate={44100*r:.0f},aresample=32000,afade=t=in:d=0.012,afade=t=out:st={n-.12:.3f}:d=0.12','-ac','1',w)
    t=ff('-i',w,'-af','volumedetect','-f','null','-');mx,mn=(float(re.search(q+r'_volume: (\S+)',t)[1]) for q in('max','mean'))
    g=min(-1.5-mx,-13-mn)
    ff('-i',w,'-af',f'volume={g:.2f}dB','-map_metadata','-1','-ar','32000','-c:a','libmp3lame','-b:a','56k','-write_xing','0',f'{out}/{k}.mp3');os.remove(w)
    print(k,f,f'{n:.2f}s gain {g:.1f}dB mean {mn+g:.1f} {os.path.getsize(f"{out}/{k}.mp3")}B')
