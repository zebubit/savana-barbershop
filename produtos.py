# Seção "Produtos" do site da Savana (22/12/2026). Edite a lista e rode: python3 produtos.py
# Ele troca o que está entre os marcadores PRODUTOS no index.html (e o CSS entre os marcadores CSS-PRODUTOS).
import os, re, urllib.parse
A = os.path.dirname(os.path.abspath(__file__))
WA = '5534998567921'
# (foto, marca, nome, detalhe, preço em reais ou None = consultar, grupo)
P = [
 ('pasta-matte-domgemiv', 'DomGemiv', 'Power Paste Matte', 'Pasta de efeito seco, sem brilho · 90 g', 65, 'cabelo'),
 ('cera-brilho-domgemiv', 'DomGemiv', 'Cera Brilho', 'Fixação com brilho para o penteado clássico · 150 g', 60, 'cabelo'),
 ('pomada-teia-domgemiv', 'DomGemiv', 'Pomada Teia', 'Cream Hair Fix, para modelar com textura · 80 g', 45, 'cabelo'),
 ('pasta-nuvem-jaboque', 'Jaboque', 'Pasta Efeito Nuvem', 'Fixação média e sem álcool · 80 g', 65, 'cabelo'),
 ('pasta-matte-jaboque', 'Jaboque', 'Pasta Efeito Matte', 'Acabamento seco, sem brilho · 80 g', 65, 'cabelo'),
 ('pomada-molhado-jaboque', 'Jaboque', 'Pomada Efeito Molhado', 'Ultra White, alta fixação · 80 g', 45, 'cabelo'),
 ('pomada-vintage-matte', 'Vintage', 'Pomada Efeito Matte', 'Efeito seco, fixação extra forte · 150 g', 55, 'cabelo'),
 ('leave-in-jaboque', 'Jaboque', 'Leave-in Finalizador', 'Anti-frizz e hidratação · 240 ml', 85, 'cabelo'),
 ('oleo-barba-domgemiv', 'DomGemiv', 'Óleo para Barba', 'Fios macios e alinhados · 30 ml', 60, 'barba'),
 ('balm-barba-domgemiv', 'DomGemiv', 'Balm para Barba', 'Hidrata e alinha os fios · 150 ml', 60, 'barba'),
 ('oleo-barba-loffe', 'Loffe', 'Óleo para Barba', 'Linha Barber Man · 35 ml', 60, 'barba'),
 ('balm-barba-loffe', 'Loffe', 'Balm para Barba', 'Linha Barber Man · 170 g', 60, 'barba'),
 ('blend-loffe', 'Loffe', 'Blend Tônico Capilar', 'Linha Barber Man · 110 ml', 100, 'tratamento'),
 ('shampoo-loffe', 'Loffe', 'Shampoo Fresh Menthol', 'Controle de oleosidade e caspa · 240 ml', None, 'tratamento'),
 ('shampoo-condicionador-tt', 'T&T 12', 'Shampoo + Condicionador', 'Kit com minoxidil na fórmula · 500 ml cada', 100, 'tratamento'),
]
G = [('todos', 'Todos'), ('cabelo', 'Cabelo'), ('barba', 'Barba'), ('tratamento', 'Tratamento')]

def R(v): return f'R$ {v}' if v is not None else 'Consulte'
def link(marca, nome, v):
    t = f'Olá! Vi no site da Savana e quero o produto {nome} {marca}' + (f' ({R(v)}).' if v else '. Qual o valor?')
    return f'https://wa.me/{WA}?text=' + urllib.parse.quote(t)

cards = ''.join(f'''<li class="pd-c r" data-g="{g}"><a href="{link(m, n, v)}" target="_blank" rel="noopener">
<div class="pd-f"><img src="FOTOS/produtos/{f}.webp" width="640" height="800" loading="lazy" alt="{n} {m}"></div>
<div class="pd-t"><span class="pd-m">{m}</span><h3>{n}</h3><p>{d}</p>
<div class="pd-b"><b>{R(v)}</b><span>Quero este<svg class="i" aria-hidden="true"><use href="#seta"/></svg></span></div></div></a></li>''' for f, m, n, d, v, g in P)

SEC = f'''<!--PRODUTOS-->
<section class="pd" id="produtos">
  <div class="wrap">
    <div class="pd-top">
      <div class="cab"><h2>Leve a Savana <em>para casa</em></h2><p>Os mesmos produtos que usamos na cadeira, para manter o corte e a barba em dia. Toque no produto e o pedido já abre no WhatsApp.</p>
        <div class="pd-ch" role="group" aria-label="Filtrar produtos">{''.join(f'<button type="button" data-g="{k}"{" aria-pressed=\"true\"" if k == "todos" else " aria-pressed=\"false\""}>{t}</button>' for k, t in G)}</div></div>
      <div class="pd-v"><video src="FOTOS/produtos/prateleira.mp4" muted loop playsinline autoplay preload="metadata" aria-hidden="true"></video><span>Na prateleira da Savana</span></div>
    </div>
    <ul class="pd-g" id="pd-g">{cards}</ul>
    <p class="pd-n">Estoque e preços podem mudar. Confirme no WhatsApp antes de passar para buscar.</p>
  </div>
</section>
<script>(function(){{var b=document.querySelectorAll('.pd-ch button'),c=document.querySelectorAll('.pd-c');b.forEach(function(x){{x.addEventListener('click',function(){{var g=x.dataset.g;b.forEach(function(y){{y.setAttribute('aria-pressed',y===x)}});c.forEach(function(k){{k.hidden=!(g==='todos'||k.dataset.g===g)}})}})}})}})();</script>
<!--/PRODUTOS-->'''

CSS = '''/*CSS-PRODUTOS*/
.pd{background:var(--navy);padding:clamp(80px,11vw,150px) 0}
.pd-top{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:end;margin-bottom:clamp(32px,5vw,56px)}
.pd-top .cab{margin-bottom:0}
.pd-v{position:relative;aspect-ratio:4/5;max-height:420px;justify-self:end;width:100%;max-width:336px;overflow:hidden;border:1px solid rgba(201,160,32,.45)}
.pd-v video{width:100%;height:100%;object-fit:cover}
.pd-v span{position:absolute;left:0;right:0;bottom:0;padding:28px 16px 12px;font-size:.75rem;letter-spacing:.18em;text-transform:uppercase;color:var(--gold2);background:linear-gradient(transparent,rgba(6,15,28,.9))}
.pd-ch{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
.pd-ch button{min-height:44px;padding:10px 20px;border:1px solid rgba(232,192,64,.45);border-radius:99px;font-size:.9rem;letter-spacing:.06em;color:var(--ink);transition:background-color .25s,color .25s}
.pd-ch button[aria-pressed="true"]{background:var(--gold);border-color:var(--gold);color:var(--navy);font-weight:600}
.pd-g{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:clamp(14px,2vw,24px)}
.pd-c[hidden]{display:none}
.pd-c a{display:flex;flex-direction:column;height:100%;background:var(--navy2);border:1px solid rgba(255,255,255,.08);transition:border-color .3s,transform .4s var(--ease)}
.pd-c a:hover{border-color:var(--gold);transform:translateY(-4px)}
.pd-f{aspect-ratio:4/5;overflow:hidden;background:#0d1626}
.pd-f img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--ease)}
.pd-c a:hover .pd-f img{transform:scale(1.05)}
.pd-t{display:flex;flex-direction:column;flex:1;padding:18px 18px 20px}
.pd-m{font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;color:var(--gold2)}
.pd-t h3{font-size:1.9rem;margin-top:6px}
.pd-t p{margin-top:6px;font-size:.92rem;color:var(--soft);flex:1}
.pd-b{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:16px;padding-top:14px;border-top:1px solid rgba(255,255,255,.1)}
.pd-b b{font:400 1.9rem/1 'Bebas Neue',Impact,sans-serif;color:var(--gold2);letter-spacing:.02em}
.pd-b span{display:inline-flex;align-items:center;gap:6px;font-size:.88rem;font-weight:600}
.pd-n{margin-top:28px;font-size:.85rem;color:var(--soft)}
@media(max-width:760px){.pd-top{grid-template-columns:1fr}.pd-v{justify-self:start;max-width:100%;aspect-ratio:16/10}.pd-g{grid-template-columns:repeat(2,minmax(0,1fr))}.pd-t{padding:14px}.pd-t h3{font-size:1.45rem}.pd-t p{font-size:.82rem}.pd-b{flex-direction:column;align-items:flex-start}.pd-b b{font-size:1.6rem}}
/*/CSS-PRODUTOS*/'''

if __name__ == '__main__':
    p = os.path.join(A, 'index.html'); s = open(p).read()
    if '<!--PRODUTOS-->' in s:
        s = re.sub(r'<!--PRODUTOS-->.*?<!--/PRODUTOS-->', lambda m: SEC, s, flags=re.S)
        s = re.sub(r'/\*CSS-PRODUTOS\*/.*?/\*/CSS-PRODUTOS\*/', lambda m: CSS, s, flags=re.S)
    else:
        s = s.replace('<section class="espaco" id="sobre">', SEC + '\n\n<section class="espaco" id="sobre">', 1)
        s = s.replace('</style>', CSS + '\n</style>', 1)
        s = s.replace('<a href="#servicos">Serviços</a>', '<a href="#servicos">Serviços</a>\n      <a href="#produtos">Produtos</a>', 1)
    open(p, 'w').write(s); print(len(P), 'produtos')
