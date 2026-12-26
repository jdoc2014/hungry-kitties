# Records Word Hunt's reading voice with Kokoro (Apache 2.0) and checks each clip by ear with Whisper.
# Usage: python3 voice.py <kokoro folder> <whisper folder> <output voice.js>. Needs: pip install sherpa-onnx lameenc numpy
import sys,re,json,base64,os,numpy as np,sherpa_onnx as so,lameenc
from concurrent.futures import ThreadPoolExecutor
K,W,OUT=sys.argv[1:4];HERE=os.path.dirname(os.path.abspath(__file__));SRC=os.environ.get('WORDS_HTML') or HERE+'/../words/index.html'
html=open(SRC,encoding='utf8').read();levels=re.search(r'const LEVELS=\[\n(.*?)\n\]\.map',html,re.S)[1]
words=sorted({re.match('[a-z]+',w)[0] for l in re.findall(r"'([^']*)'\]",levels) for w in l.split()})
SAY={'_read':'Read the word.','_which':'Which picture is it?','_hear':'Which word says:','_says':'This word says:','_later':"We'll practice that one again later.",'_great':'Great reading!','_super':'Super reading!','_wow':'Wow, you read it!','_did':'You did it!','_store':'Welcome to the star store!','_more':'You need more stars for that one.','_yours':"It's yours!",**{f'_s{n}':f'You got {w} star{"s" if n!=1 else ""}!' for n,w in enumerate(['no','one','two','three','four','five'])}}
SAY['_s0']="Let's try those words again!"
SAME={'see':'sea c','two':'to too','for':'four','four':'for','eight':'ate','our':'hour are','read':'reed','sun':'son','one':'won','rose':'rows','bee':'be b','you':'u','eat':'','there':'their theyre','so':'sew','we':'wee','bus':'','which':'witch','ten':'10','six':'6','the':'thee','ring':'wring','nut':'','pie':'pi','flag':'','key':'','with':''}
NUM={'1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','10':'ten'}
VOICE_ID=int(os.environ.get('SID','3'))
def tts():return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=K+'/model.int8.onnx',voices=K+'/voices.bin',tokens=K+'/tokens.txt',data_dir=K+'/espeak-ng-data'),num_threads=2)))
def asr():return so.OfflineRecognizer.from_whisper(encoder=W+'/base.en-encoder.int8.onnx',decoder=W+'/base.en-decoder.int8.onnx',tokens=W+'/base.en-tokens.txt',num_threads=2)
def trim(a,r):
    e=np.abs(a);k=int(r*.01);env=np.convolve(e,np.ones(k)/k,'same');on=np.where(env>.012)[0]
    a=a[max(0,on[0]-int(r*.04)):on[-1]+int(r*.09)].copy();f=int(r*.012);a[:f]*=np.linspace(0,1,f);a[-3*f:]*=np.linspace(1,0,3*f);return a*(.8/np.abs(a).max())
def work(job):
    t,a=tts(),asr()
    def gen(x,s):g=t.generate(x,sid=VOICE_ID,speed=s);return trim(np.array(g.samples,dtype=np.float32),g.sample_rate),g.sample_rate
    def hear(x,r):s=a.create_stream();s.accept_waveform(r,x);a.decode_stream(s);return s.result.text
    Z=lambda r,x:np.zeros(int(r*x),np.float32);last=lambda h:(lambda t:NUM.get(t,t))((re.findall(r"[a-z0-9]+",h.lower().replace("'",''))or[''])[-1])
    # the pause between the two sentences is the longest quiet stretch
    def cut(x,r):
        k=int(r*.01);n=len(x)//k;q=[np.abs(x[i*k:(i+1)*k]).max()<.02 for i in range(n)];best=(0,0);i=0
        while i<n:
            j=i
            while j<n and q[j]:j+=1
            if j-i>best[0] and j<n:best=(j-i,j)
            i=j+1
        return trim(x[max(0,best[1]*k-int(r*.03)):],r) if best[0]>12 else None
    out={}
    for w in job:
        if w[0]=='_':c,r=gen(SAY[w],.92);out[w]=(c,r,hear(np.concatenate([Z(r,.3),c,Z(r,.5)]),r),True);continue
        spell={'read':'reed'}.get(w,w) # said the way a child is asked to read it
        good=lambda h:last(h)==w or last(h) in SAME.get(w,'').split()
        for text,sp in[(f'This word says {spell}.',.85),(f'This word says: {spell}.',.8),(f'This word says "{spell}".',.9)]:
            c,r=gen(text,sp);h=hear(np.concatenate([Z(r,.3),c,Z(r,.5)]),r);out['s_'+w]=(c,r,h,good(h))
            if good(h):break
        for text,sp in[(f'Can you read this word? {w.capitalize()}.',.85),(f'What does it say? {w.capitalize()}.',.85),(f'Can you read this word? {w.capitalize()}!',.8),(f'What is this word? {w}.',.9)]:
            g=t.generate(text,sid=VOICE_ID,speed=sp);r=g.sample_rate;c=cut(np.array(g.samples,dtype=np.float32),r)
            if c is None or len(c)>r*1.1:continue
            h=hear(np.concatenate([Z(r,.3),c,Z(r,.5)]),r)
            if good(h) and len(re.findall(r'[a-z0-9]+',h.lower()))==1:out[w]=(c,r,h,True);break
    return out
def mp3(c,r):
    e=lameenc.Encoder();e.set_bit_rate(48);e.set_in_sample_rate(r);e.set_channels(1);e.set_quality(2);e.silence();return bytes(e.encode((c*32767).astype(np.int16).tobytes())+e.flush())
if __name__=='__main__':
    jobs=words+list(SAY);only=os.environ.get('ONLY');jobs=only.split() if only else jobs;n=int(os.environ.get('JOBS','2'));res={}
    with ThreadPoolExecutor(n) as ex:
        for o in ex.map(work,[jobs[i::n] for i in range(n)]):res.update(o)
    for k in res:
        if k[0]=='_' or not res[k][3]:print('phrase' if k[0]=='_' else 'UNSURE',k,'| heard:',res[k][2],'| s',round(len(res[k][0])/res[k][1],2))
    print('no clean single word, the sentence is used instead:',*[w for w in jobs if w[0]!='_' and w not in res])
    open(OUT,'w').write('// Recorded reading voice, made by tools/voice.py. s_word: the sentence; word: the word alone, if it came out clear; _x: phrases; all mp3 in base64\nwindow.VOICE={\n'+',\n'.join(f'{k}:"{base64.b64encode(mp3(*res[k][:2])).decode()}"' for k in sorted(res))+'\n};\n')
    print(len(res),'clips',os.path.getsize(OUT)//1024,'KB')
