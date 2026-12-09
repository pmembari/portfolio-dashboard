import os,json,urllib.request,urllib.parse
token=os.environ['TELEGRAM_BOT_TOKEN']
allowed={int(x.strip()) for x in os.environ['TELEGRAM_ALLOWED_USER_IDS'].split(',') if x.strip()}
def api(method, **params):
    req=urllib.request.Request('https://api.telegram.org/bot'+token+'/'+method,data=json.dumps(params).encode(),headers={'Content-Type':'application/json'})
    try:
        with urllib.request.urlopen(req,timeout=30) as r: result=json.load(r)
    except Exception:
        raise RuntimeError('Telegram API request failed: '+method) from None
    if not result.get('ok'): raise RuntimeError('Telegram API rejected '+method)
    return result['result']
def send(chat,text,menu=False):
    args={'chat_id':chat,'text':text}
    if menu: args['reply_markup']={'keyboard':[['/projects','/website'],['/help']], 'resize_keyboard':True}
    api('sendMessage',**args)
import re, pathlib, subprocess, hashlib
statefile=pathlib.Path('.telegram-state.enc')
os.environ['STATE_PASSWORD']=token
def crypt(data,decrypt=False):
    args=['openssl','enc','-aes-256-cbc','-pbkdf2','-iter','200000','-pass','env:STATE_PASSWORD']
    if decrypt: args.append('-d')
    return subprocess.run(args,input=data,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,check=True).stdout
state=json.loads(crypt(statefile.read_bytes(),True)) if statefile.exists() else {'offset':0,'drafts':{}}
def save():
    statefile.write_bytes(crypt(json.dumps(state,ensure_ascii=False).encode()))
def projects():
    source=pathlib.Path('projects.js').read_text()
    m=re.search(r'const projects\s*=\s*',source)
    items,end=json.JSONDecoder().raw_decode(source[m.end():])
    return source,m.end(),end,items
def publish(d):
    source,start,end,items=projects()
    p=d['project']
    if any(x['id']==p['id'] for x in items): raise ValueError('Project already published')
    if not p.get('image'): raise ValueError('Upload at least one image first')
    items.append(p)
    pathlib.Path('projects.js').write_text(source[:start]+json.dumps(items,ensure_ascii=False,indent=2)+source[start+end:])
def photo(m,d):
    f=m.get('document') or (m.get('photo') or [None])[-1]
    if not f: return False
    if f.get('file_size',0)>15*1024*1024: raise ValueError('Image too large; maximum 15 MB')
    if m.get('document') and f.get('mime_type') not in ('image/jpeg','image/png','image/webp'): raise ValueError('Send JPEG, PNG or WebP')
    info=api('getFile',file_id=f['file_id'])
    try:
        with urllib.request.urlopen('https://api.telegram.org/file/bot'+token+'/'+info['file_path'],timeout=45) as r: blob=r.read(15*1024*1024+1)
    except Exception: raise ValueError('Image download failed') from None
    ext='jpg' if blob.startswith(b'\xff\xd8\xff') else 'png' if blob.startswith(b'\x89PNG\r\n\x1a\n') else 'webp' if blob[:4]==b'RIFF' and blob[8:12]==b'WEBP' else None
    if not ext or len(blob)>15*1024*1024: raise ValueError('Unsupported image')
    # Draft images are kept in Telegram until publication; store file IDs, not private images in Git.
    d.setdefault('files',[]).append({'id':f['file_id'],'section':d['section'],'caption':m.get('caption','')})
    return True
def materialize(d):
    p=d['project']
    for f in d.get('files',[]):
        info=api('getFile',file_id=f['id'])
        try:
            with urllib.request.urlopen('https://api.telegram.org/file/bot'+token+'/'+info['file_path'],timeout=45) as r: blob=r.read(15*1024*1024+1)
        except Exception: raise ValueError('Image download failed') from None
        ext='jpg' if blob.startswith(b'\xff\xd8\xff') else 'png' if blob.startswith(b'\x89PNG\r\n\x1a\n') else 'webp' if blob[:4]==b'RIFF' and blob[8:12]==b'WEBP' else None
        if not ext or len(blob)>15*1024*1024: raise ValueError('Unsupported image')
        path='assets/telegram/'+hashlib.sha256(blob).hexdigest()+'.'+ext
        pathlib.Path(path).parent.mkdir(parents=True,exist_ok=True)
        pathlib.Path(path).write_bytes(blob)
        p.setdefault('documents',{}).setdefault(f['section'],[]).append({'src':path,'caption':f['caption'],'alt':f['caption'] or p['title']})
        if not p.get('image'): p['image']=path
def handle(m):
    chat=m['chat']['id']; uid=str(m['from']['id']); text=m.get('text','').strip(); cmd=text.split(' ',1)[0].split('@')[0]; drafts=state['drafts']; d=drafts.get(uid)
    if cmd in ('/start','/help'):
        send(chat,'Welcome! /newproject creates a project. /projects lists published projects. /section NAME selects a section. Send photos, /preview, then /publish. /cancel discards draft. /website opens portfolio.',True)
    elif cmd=='/website': send(chat,'https://pmembari.github.io/portfolio/')
    elif cmd=='/projects': send(chat,'Published projects:\n'+'\n'.join(p['title'] for p in projects()[3]))
    elif cmd=='/newproject':
        if d: send(chat,'You already have a draft. Use /cancel first.'); return
        drafts[uid]={'step':'title','project':{'id':hashlib.sha256((uid+str(m['message_id'])).encode()).hexdigest()[:16],'sample':False,'documents':{},'customSections':[]},'section':'concept'}
        send(chat,'Send the project title.')
    elif cmd=='/cancel': drafts.pop(uid,None); send(chat,'Draft discarded.')
    elif not d: send(chat,'Use /newproject to begin.')
    elif cmd=='/preview': send(chat,json.dumps({k:v for k,v in d['project'].items() if k!='documents'},ensure_ascii=False)[:2500]+'\nImages: '+str(len(d.get('files',[])))+'\nUse /publish to confirm.')
    elif cmd=='/publish':
        if d['step']!='images' or not d.get('files'): send(chat,'Complete title, category, description and upload an image first.'); return
        materialize(d); publish(d); drafts.pop(uid); state.setdefault('notifications',[]).append(chat)
    elif cmd=='/section':
        if d['step']!='images': send(chat,'Complete project details first.'); return
        name=text.partition(' ')[2].strip()
        if not name: send(chat,'Use /section Floor plans or /section Your custom name'); return
        categories={'concept':'concept','site analysis':'siteAnalysis','site plans':'sitePlans','diagrams':'diagrams','floor plans':'floorPlans','elevations':'elevations','sections':'sections','exterior renders':'exterior','interior renders':'interior'}
        key=categories.get(name.lower(),'custom-'+hashlib.sha256(name.lower().encode()).hexdigest()[:12])
        if key.startswith('custom-') and not any(x[0]==key for x in d['project']['customSections']): d['project']['customSections'].append([key,name])
        d['section']=key; send(chat,'Selected '+name+'. Send images.')
    elif d['step'] in ('title','category','description') and text and not text.startswith('/'):
        step=d['step']; d['project'][step]=text; d['step']={'title':'category','category':'description','description':'images'}[step]
        send(chat,{'category':'Send project category.','description':'Send project description.','images':'Send images for Concept, or use /section NAME. Then /preview and /publish.'}[d['step']])
    elif d['step']=='images' and photo(m,d): send(chat,'Image received. Send more, /section NAME, /preview or /publish.')
    else: send(chat,'Use /help for commands.')
def main():
    if os.getenv('NOTIFY_ONLY'):
        for chat in state.pop('notifications',[]): send(chat,'Project committed to GitHub. Website deployment is queued: https://pmembari.github.io/portfolio/')
        save()
        return
    if len(allowed)<1: raise RuntimeError('No authorized users configured')
    me=api('getMe')
    print('Connected bot: @'+me['username'],flush=True)
    print('Authorized accounts: '+str(len(allowed)),flush=True)
    hook=api('getWebhookInfo')
    if hook.get('url'): raise RuntimeError('Existing webhook prevents polling; remove webhook first')
    updates=api('getUpdates',offset=state['offset'],timeout=0,limit=100,allowed_updates=['message'])
    print('Queued updates: '+str(len(updates)),flush=True)
    accepted=0
    rejected=0
    for u in updates:
        m=u.get('message',{})
        if m.get('chat',{}).get('type')=='private' and m.get('from',{}).get('id') in allowed:
            accepted+=1
            try: handle(m)
            except ValueError as e: send(m['chat']['id'],str(e))
        else:
            rejected+=1
            if m.get('chat',{}).get('type')=='private' and m.get('text','').strip()=='/start':
                send(m['chat']['id'],'This account is not authorized. Ask the portfolio owner to check your Telegram user ID.')
        state['offset']=u['update_id']+1
    print(f'Authorized updates: {accepted}; rejected updates: {rejected}',flush=True)
    save()
if __name__=='__main__': main()
