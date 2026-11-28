import sys; sys.path.insert(0,'/home/user/pjn2')
import build
from build import *
SRC='/home/user/metabolismoreativado/jejum-noturno/pdf-src/'
def mk(src,title,kick,hand,sub,intro,out,why):
    R=parse(src); d=Doc(title)
    build.WHY.update(why)
    cover(d,kick,title.replace(' ','<br>',1),hand,sub,'Bônus do Protocolo Jejum Noturno. Material educativo, não substitui orientação profissional.')
    d.pg(intro+AVISO)
    items=''.join('<li><span>%02d · %s</span><span>%d</span></li>'%(k+1,e(r['n']),k+4) for k,r in enumerate(R))
    d.pg('<div class="kick">Índice</div><h2>As receitas</h2><ul class="idx" style="list-style:none">%s</ul>'%items)
    for k,r in enumerate(R): recipe(d,r,k+1)
    d.render(SRC+out); print(out,len(R),len(d.pages))
mk('/home/user/pjn2/bump_fds.txt','Cardápio do Fim de Semana','Bônus · as 2 noites de pausa','pausa sem virar delivery','15 receitas de pizza, lanche, petisco e doce pras noites livres da semana.',
'''<div class="kick">Como usar</div><h2>A pausa faz parte do método</h2><p class="lead">Nas 2 noites de pausa você come o que quiser. Este cardápio existe pra que "o que quiser" seja gostoso, feito em casa e não um pedido de delivery às 22h.</p>
<div class="box m"><ul class="d"><li>Escolha 1 receita pra cada noite de pausa no começo da semana.</li><li>Compre os ingredientes junto com a lista da semana.</li><li>Mesmo na pausa, escove os dentes antes de deitar.</li><li>No dia seguinte, volte ao roteiro sem compensar.</li></ul></div>''','fds-v2.html',
{'PIZZAS E LANCHES':'Feito em casa, na porção certa: você aproveita a noite livre sem o exagero do delivery.','PETISCOS':'Petisco assado, não frito: dá pra dividir no jogo ou no filme sem pesar.','DOCE DE FIM DE SEMANA':'Doce de porção única: a vontade é atendida e a noite termina ali.'})
mk('/home/user/pjn2/bump_marmitas.txt','Marmitas do Jantar','Bônus · cozinhe 1 vez, jante a semana toda','o jantar já está pronto','15 jantares pra preparar no domingo e só esquentar durante a semana.',
'''<div class="kick">Como usar</div><h2>Domingo de 90 minutos, semana inteira resolvida</h2><p class="lead">O belisco começa quando você chega cansada e não tem nada pronto. Com o jantar já no pote, você esquenta, come e fecha a cozinha.</p>
<div class="box m"><ul class="d"><li>Escolha 2 ou 3 receitas por semana.</li><li>Siga o "Plano do domingo" (receita 01).</li><li>Geladeira: até 4 dias. Freezer: até 2 meses.</li><li>Use potes de vidro com tampa e etiquete com a data.</li></ul></div>''','marmitas-v2.html',
{'COMO MONTAR':'Com tudo pronto, a decisão do jantar é tomada no domingo, não às 21h com fome.','MARMITAS':'Jantar pronto e porcionado: você come o prato inteiro e não fica beliscando enquanto cozinha.'})
