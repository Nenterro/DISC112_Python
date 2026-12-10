import subprocess, sys, numpy as np
mp4=sys.argv[1]; W,H=960,540; fps=10
p=subprocess.Popen(['ffmpeg','-v','error','-i',mp4,'-vf',f'fps={fps},scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
bg=None;i=0;hits=[]
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    f=np.frombuffer(b,np.uint8).reshape(H,W).astype(int)
    if bg is None: bg=int(np.median(f))
    m=4
    edges={'top':f[:m],'bot':f[-m:],'left':f[:,:m],'right':f[:,-m:]}
    out=[k for k,e in edges.items() if (abs(e-bg)>10).sum()>2]
    if out: hits.append((i/fps,out))
    i+=1
print('bg',bg,'frames',i)
prev=None
for t,o in hits:
    print(f'{t:7.1f} {o}')
