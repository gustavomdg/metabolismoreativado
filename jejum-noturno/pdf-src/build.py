import re, sys, html
SRC='/home/user/metabolismoreativado/jejum-noturno/pdf-src/'
old=open(SRC+'protocolo.html').read()
CSS=re.search(r'<style>(.*?)</style>',old,re.S).group(1)
CSS+='''
.rc-h{background:var(--g);color:#fff;border-radius:5mm;padding:9mm 9mm 8mm;margin-bottom:6mm;position:relative;overflow:hidden}
.rc-h .cat{color:var(--y);font-weight:800;font-size:8.5pt;letter-spacing:.14em;text-transform:uppercase}
.rc-h h2{color:#fff;margin:2mm 0 3mm;font-size:22pt}
.rc-h .meta span{display:inline-block;background:rgba(255,255,255,.12);border-radius:10mm;padding:1mm 4mm;margin-right:2mm;font-size:9.5pt;font-weight:600}
.rc-h .n{position:absolute;right:8mm;top:4mm;font-size:46pt;font-weight:900;color:var(--t);opacity:.9}
.rc{display:grid;grid-template-columns:1fr 1.35fr;gap:7mm}
.rc ul{padding-left:5mm}.rc li{margin-bottom:1.8mm;font-size:10.8pt}
.rc ol{padding-left:6mm}.rc ol li{margin-bottom:2.6mm}
.sec{background:var(--g);color:#fff;display:flex;flex-direction:column;justify-content:center}
.sec h1{color:#fff;font-size:40pt}.sec .hand{color:var(--y);font-size:24pt;margin-top:4mm}
.sec p{color:#e9f5ee;font-size:13pt;margin-top:8mm;max-width:150mm}
.idx li{display:flex;justify-content:space-between;border-bottom:1px dashed var(--ln);padding:1.3mm 0;font-size:10pt}
.idx li span:last-child{color:var(--t);font-weight:800}
.cols{columns:2;column-gap:8mm}
'''
def parse(f):
    txt=open(f).read(); cats=[]; cur=None
    for block in re.split(r'\n\s*\n',txt):
        lines=[l for l in block.strip().split('\n') if l.strip()]
        rec=None
        for l in lines:
            if l.startswith('@'): continue
            if l.startswith('# '): cur=l[2:].strip(); continue
            if l.startswith('I: '): rec['I']=[x.strip() for x in l[3:].split(';')]
            elif l.startswith('P: '): rec['P']=[x.strip() for x in l[3:].split(';')]
            elif l.startswith('D: '): rec['D']=l[3:].strip()
            elif '|' in l:
                n,t,p=[x.strip() for x in l.split('|')]; rec={'n':n,'t':t,'p':p,'cat':cur}; cats.append(rec)
    return cats
e=html.escape
class Doc:
    def __init__(s,title): s.pages=[]; s.title=title
    def pg(s,body,cls=''):
        s.pages.append((cls,body))
    def render(s,out):
        N=len(s.pages); h=['<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>%s</title><style>%s</style></head><body>'%(e(s.title),CSS)]
        for i,(cls,b) in enumerate(s.pages):
            num='' if 'cover' in cls or 'sec' in cls else '<div class="num"><span>%s</span><span>%d</span></div>'%(e(s.title),i+1)
            h.append('<section class="pg %s">%s%s</section>'%(cls,b,num))
        h.append('</body></html>'); open(out,'w').write(''.join(h))
WHY={'FRANGO':'Proteína magra que dá saciedade por horas, com legumes que enchem o prato sem pesar.','CARNE':'Carne é proteína densa: o corpo leva tempo pra digerir e a fome demora a voltar.','OVOS':'Ovo é proteína completa, barata e rápida: segura a fome com pouca quantidade.','PEIXE E ATUM':'Peixe é proteína leve, fácil de digerir antes de dormir.','SOPAS E CALDOS':'O caldo quente ocupa o estômago e dá sensação de jantar completo.','DOCES':'Porção pequena e doçura da própria fruta: fecha o jantar sem abrir a vontade.','CHÁS E BEBIDAS QUENTES':'Bebida quente no sofá ocupa as mãos e a boca na hora em que o belisco costuma aparecer.'}
PAR={}
def recipe(d,r,k):
    ing=''.join('<li>%s</li>'%e(x) for x in r['I']); ps=''.join('<li>%s</li>'%e(x) for x in r['P'])
    d.pg('''<div class="rc-h"><div class="cat">%s</div><h2>%s</h2><div class="meta"><span>⏱ %s</span><span>🍽 %s</span></div><div class="n">%02d</div></div>
<div class="rc"><div class="box" style="margin:0"><h3 style="margin-top:0">Ingredientes</h3><ul>%s</ul></div><div><h3 style="margin-top:0">Modo de preparo</h3><ol>%s</ol>
<div class="box y"><b>Dica:</b> %s</div></div></div>
<div class="box g" style="margin-top:6mm"><h3 style="margin-top:0">Por que funciona à noite</h3><p style="margin:0">%s</p></div>%s
<div class="box"><span class="small">Minhas anotações (deu certo? o que mudar?)</span><div class="lines"><div></div><div></div><div></div></div></div>'''%(e(r['cat']),e(r['n']),e(r['t']),e(r['p']),k,ing,ps,e(r['D']),WHY.get(r['cat'],''),('<div class="box m"><b>Feche a noite com:</b> %s</div>'%e(PAR[r['n']]) if r['n'] in PAR else '')))
def cover(d,kick,title,hand,sub,foot):
    d.pg('''<div><div class="moon"></div><div class="kick" style="color:var(--y)">%s</div><h1>%s</h1><div class="hand">%s</div><p class="sub">%s</p></div><div class="foot">%s</div>'''%(kick,title,hand,sub,foot),'cover')
def sec(d,kick,title,hand,p):
    d.pg('<div class="kick" style="color:var(--y)">%s</div><h1>%s</h1><div class="hand">%s</div><p>%s</p>'%(kick,title,hand,p),'sec')
AVISO='<div class="box y"><h3 style="margin-top:0">Aviso importante</h3><p style="margin:0;font-size:10pt">Material educativo sobre alimentação e hábitos. Não substitui orientação de profissional de saúde. Se você tem diabetes, usa medicação contínua, está grávida ou amamentando, tem alergias ou histórico de transtorno alimentar, converse com um profissional antes de mudar sua alimentação ou fazer qualquer tipo de jejum.</p></div>'
