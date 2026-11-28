import sys,re; sys.path.insert(0,'/home/user/pjn2')
from build import *
secs=re.findall(r'<section class="pg[^"]*">(.*?)</section>',old,re.S)
def clean(x):
    x=re.sub(r'<div class="num">.*?</div>\s*$','',x.strip(),flags=re.S)
    M={'2':'"Como usar"','4':'"Seu horário de corte"','6':'"Cola rápida"','13':'"Respostas prontas"','15':'"Registro da semana"'}
    x=re.sub(r'(?:na |da )?página (\d+)',lambda m:'na página '+M.get(m.group(1),'')if m.group(1) in M else m.group(0),x)
    x=x.replace('na página "','em "')
    return x
J=parse('/home/user/pjn2/receitas.txt')
jant=[r for r in J if r['cat'] in('FRANGO','CARNE','OVOS','PEIXE E ATUM','SOPAS E CALDOS')]
doce=[r for r in J if r not in jant]
assert len(jant)==30 and len(doce)==20,(len(jant),len(doce))
d=Doc('Protocolo Jejum Noturno')
import build
for k,r in enumerate(jant): build.PAR[r['n']]=doce[k%12]['n']+' ou '+doce[12+k%8]['n'].lower()
cover(d,'30 jantares · 20 doces e chás · roteiro de 7 noites','Protocolo<br>Jejum Noturno','feche a cozinha, feche o dia','O cardápio e o roteiro para quem termina o jantar e continua beliscando até dormir.','Material educativo sobre alimentação e hábitos. Leia o aviso da página 2 antes de começar.')
# indice
n0=3
d.pg('''<div class="kick">Antes de começar</div><h2>Como usar este material</h2>
<p class="lead">Aqui você tem o que comer no jantar, o que fazer quando a vontade de doce bater e um roteiro pronto pra seguir sem pensar.</p>
<ol class="toc" style="list-style:none;margin:5mm 0">
<li><span>Parte 1 · Comece aqui: o Fechamento Noturno</span><span>3</span></li>
<li><span>Parte 2 · 30 Jantares que Seguram até Dormir</span><span>8</span></li>
<li><span>Parte 3 · 20 Doces e Chás da Noite</span><span>40</span></li>
<li><span>Parte 4 · Roteiro de 7 Noites</span><span>62</span></li>
<li><span>Parte 5 · Lista de compras e registro da semana</span><span>66</span></li></ol>
<div class="box m"><h3 style="margin-top:0">Em 3 linhas</h3><ul class="d"><li>Escolha seu horário de corte e feche a cozinha nele.</li><li>Jante uma receita da Parte 2 e feche com um doce ou chá da Parte 3.</li><li>Siga o roteiro de 7 noites: 5 guiadas e 2 de pausa.</li></ul></div>'''+AVISO)
sec(d,'Parte 1','Comece aqui','o Fechamento Noturno','Antes das receitas: por que o belisco acontece, o seu horário de fechar a cozinha e os 7 passos que dão um fim combinado à noite.')
for i in (2,3,4,5): d.pg(clean(secs[i]))
sec(d,'Parte 2','30 Jantares que<br>Seguram até Dormir','proteína e fibra no prato','Receitas com ingrediente de mercado e preparo em até 30 minutos. A ideia é jantar bem pra fome não voltar às 22h.')
def idx(lst,start):
    items=''.join('<li><span>%02d · %s</span><span>%d</span></li>'%(k+1,e(r['n']),start+k) for k,r in enumerate(lst))
    return '<div class="kick">Índice</div><h2>As receitas</h2><ul class="idx cols" style="list-style:none">%s</ul>'%items
d.pg(idx(jant,len(d.pages)+2))
for k,r in enumerate(jant): recipe(d,r,k+1)
sec(d,'Parte 3','20 Doces e<br>Chás da Noite','o sinal de fim do jantar','Doces de porção pequena, sem açúcar refinado, e bebidas quentes pra hora em que a vontade aperta. Sirva junto com o jantar, nunca depois.')
d.pg(idx(doce,len(d.pages)+2))
for k,r in enumerate(doce): recipe(d,r,k+1)
sec(d,'Parte 4','Roteiro de<br>7 Noites','5 guiadas + 2 de pausa','Cada noite já diz o que jantar, como fechar e qual passo treinar. É só seguir.')
N=lambda s:next(r['n'] for r in J if r['n'].startswith(s))
plano=[('1','Frango grelhado com legumes salteados','Chá de camomila com maçã','Fechar a cozinha no horário de corte e não voltar lá.'),
('2','Ovos mexidos cremosos com tomate','Banana assada com canela','Servir o doce junto com o jantar: é o seu sinal de fim.'),
('3','Sopa de abóbora com gengibre','Chá de canela com cravo','Depois de escovar os dentes, 10 minutos longe da cozinha e da TV.'),
('4','Carne moída com abobrinha','Pudim de chia com morango','Anotar o horário da vontade e usar um chá 10 minutos antes dele.'),
('5','Tilápia assada com limão e legumes','Chocolate quente leve','Fazer os 7 passos em sequência, sem olhar o material.'),
('6 · pausa','Livre (ou pizza do Cardápio do Fim de Semana)','Livre','Só escove os dentes antes de deitar.'),
('7 · pausa','Livre','Livre','Volte ao roteiro amanhã, sem compensar.')]
rows=''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>'%(a,e(b),e(c),e(x)) for a,b,c,x in plano)
d.pg('<div class="kick">Sua primeira semana</div><h2>O roteiro, noite a noite</h2><table><tr><th>Noite</th><th>Jantar</th><th>Sinal de fim</th><th>Passo do dia</th></tr>%s</table><div class="box m" style="margin-top:5mm"><p style="margin:0"><b>Da segunda semana em diante:</b> troque os jantares e doces por qualquer receita das Partes 2 e 3. O roteiro (corte, sinal de fim, cozinha fechada, dentes, 10 min fora, resposta pronta, cama) continua o mesmo.</p></div>'%rows)
d.pg(clean(secs[12]))
d.pg(clean(secs[13]))
sec(d,'Parte 5','Lista de compras<br>e registro','pra semana andar sozinha','Compre uma vez, cozinhe uma vez e siga a semana sem decidir nada às 21h.')
d.pg('''<div class="kick">Semana 1</div><h2>Lista de compras</h2><div class="two">
<div class="box" style="margin:0"><h3 style="margin-top:0">Proteínas</h3><ul class="c"><li>4 filés de frango</li><li>250 g de carne moída magra</li><li>2 filés de tilápia</li><li>1 dúzia de ovos</li></ul>
<h3>Hortifrúti</h3><ul class="c"><li>1 abóbora cabotiá pequena</li><li>2 abobrinhas</li><li>2 cenouras</li><li>4 tomates</li><li>2 cebolas e 1 cabeça de alho</li><li>1 limão</li><li>Folhas verdes</li><li>Gengibre</li><li>3 bananas, 1 maçã, morangos</li></ul></div>
<div class="box" style="margin:0"><h3 style="margin-top:0">Despensa</h3><ul class="c"><li>Azeite</li><li>Chia</li><li>Cacau em pó</li><li>Canela em pau e em pó, cravo</li><li>Camomila</li><li>Leite</li><li>Orégano, páprica, sal e pimenta</li><li>Requeijão light</li></ul>
<h3>Pra ter sempre</h3><ul class="c"><li>Potes de vidro com tampa</li><li>Chás variados</li><li>Frutas pra assar</li></ul></div></div>''')
d.pg(clean(secs[14]))
d.pg(clean(secs[15]))
d.render(SRC+'protocolo-v2.html'); print(len(d.pages))
