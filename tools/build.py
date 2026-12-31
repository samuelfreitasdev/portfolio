"""Gera as páginas do site, o robots.txt e o sitemap.xml. Uso: python3 tools/build.py"""
import json
import os
import pathlib
import re
import sys
EMAIL=os.environ.get('CONTACT_EMAIL','').strip()
if not EMAIL: sys.exit('Defina a variável de ambiente CONTACT_EMAIL com o e-mail de contato do site. Nada foi gerado.')
ROOT=pathlib.Path(__file__).resolve().parent.parent
P=str(ROOT)
SVG=(ROOT/'tools'/'map.svg').read_text()
HEADJS='<script>let q=new URLSearchParams(location.search).get("tema");try{q=q||localStorage.getItem("tema")}catch(e){}document.documentElement.dataset.theme=q||(matchMedia("(prefers-color-scheme: light)").matches?"light":"dark")</script>'
FONTS='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500&family=Geist+Mono:wght@400&display=swap">'
SITE='https://samuelfreitas.com.br/'
GH='https://github.com/samuelfreitasdev'
M1='https://medium.com/@fresamuel/estimating-location-from-noisy-gps-coordinates-61ab94f1a281'
M2='https://medium.com/@fresamuel/hexagonal-architecture-in-kotlin-pluggable-algorithms-behind-a-pure-domain-bc4a704a5e4d'
MEDIUM='https://medium.com/@fresamuel'

def L(en,pt): return {'en':en,'pt':pt}
def person(lang):
    data={'@context':'https://schema.org','@type':'Person','name':'Samuel Freitas','url':SITE,
      'jobTitle':'Senior software engineer' if lang=='en' else 'Engenheiro de software sênior',
      'alumniOf':{'@type':'CollegeOrUniversity','name':'Federal University of Ceará' if lang=='en' else 'Universidade Federal do Ceará'},
      'knowsAbout':['Go','Kotlin','Java','Event-driven architecture','Apache Kafka','AWS','Location estimation'],
      'sameAs':[GH,'https://www.linkedin.com/in/fresamuel',MEDIUM]}
    return '<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False,separators=(',',':'))+'</script>\n'

# imagem de prévia de compartilhamento (og:image) de cada página
OG_IMAGES={'index.html':'og-home-{lang}.jpg','geocoder.html':'geocoder.png','parallel-sort.html':'parallel-sort.png',
    'chest-xray.html':'og-chest-xray.jpg','coin-counting.html':'og-coin-counting.jpg'}
def page(lang,name,title,desc,body,extra_js=''):
    t=lambda en,pt: en if lang=='en' else pt
    up='' if lang=='en' else '../'
    home='index.html'
    pre='' if name=='index.html' else home
    url=lambda l: SITE+('' if l=='en' else 'pt/')+('' if name=='index.html' else name)
    other=('pt/'+name) if lang=='en' else ('../'+name)
    olabel,olang,oname=('PT','pt-BR','Ver em português') if lang=='en' else ('EN','en','Read in English')
    current=' aria-current="page"' if name=='index.html' else ''
    nav=(f'<a href="{pre or "#top"}"{current}>{t("Home","Início")}</a>'
         f'<a href="{pre}#{t("projects","projetos")}">{t("Projects","Projetos")}</a>'
         f'<a href="{pre}#{t("experience","experiencia")}">{t("Experience","Experiência")}</a>'
         f'<a href="{pre}#{t("about","sobre")}">{t("About","Sobre")}</a>'
         f'<a href="{GH}">GitHub</a>'
         f'<span class="tools"><a href="{other}" lang="{olang}" hreflang="{olang}" aria-label="{olabel}: {oname}">{olabel}</a>'
         f'<button type="button" class="theme">{t("Light theme","Tema claro")}</button></span>')
    theme=('<script>{const r=document.documentElement,b=document.querySelector(".theme"),m=matchMedia("(prefers-color-scheme: light)"),sys=()=>m.matches?"light":"dark",p=()=>b.textContent=r.dataset.theme==="light"?'
      f'"{t("Dark theme","Tema escuro")}":"{t("Light theme","Tema claro")}";p();b.addEventListener("click",()=>{{r.dataset.theme=r.dataset.theme==="light"?"dark":"light";try{{r.dataset.theme===sys()?localStorage.removeItem("tema"):localStorage.setItem("tema",r.dataset.theme)}}catch(e){{}};p()}});m.addEventListener("change",()=>{{let c;try{{c=localStorage.getItem("tema")}}catch(e){{}}if(!c){{r.dataset.theme=sys();p()}}}})}}</script>')
    totop=(f'<button type="button" class="btn to-top" aria-label="{t("Back to top","Voltar ao topo")}" hidden><span aria-hidden="true">↑</span>&nbsp;{t("Top","Topo")}</button>\n'
      '<script>{const b=document.querySelector(".to-top"),u=()=>b.hidden=scrollY<400;u();addEventListener("scroll",u,{passive:true});b.addEventListener("click",()=>{document.querySelector(".wordmark").focus({preventScroll:true});scrollTo({top:0,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"})})}</script>\n')
    return (f'<!doctype html>\n<html lang="{t("en","pt-BR")}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
      f'<title>{title}</title>\n<meta name="description" content="{desc}">\n<link rel="canonical" href="{url(lang)}">\n'
      f'<link rel="alternate" hreflang="en" href="{url("en")}">\n<link rel="alternate" hreflang="pt-BR" href="{url("pt")}">\n<link rel="alternate" hreflang="x-default" href="{url("en")}">\n'
      f'<meta property="og:type" content="website">\n<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{url(lang)}">\n<meta property="og:image" content="{SITE}img/{OG_IMAGES[name].format(lang=lang)}">\n'
      f'{person(lang) if name=="index.html" else ""}{HEADJS}\n{FONTS}\n<link rel="stylesheet" href="{up}styles.css">\n</head>\n<body>\n<a class="skip" href="#top">{t("Skip to content","Pular para o conteúdo")}</a>\n'
      f'<header class="container"><div class="nav"><a class="wordmark" href="{pre or "#top"}">Samuel Freitas</a><nav class="links" aria-label="{t("Main","Principal")}">{nav}</nav></div></header>\n'
      f'<main id="top">\n{body}\n</main>\n<footer class="footer"><div class="container"><span>Samuel Freitas</span><a class="text-link" href="{GH}">GitHub</a></div></footer>\n{totop}{extra_js}{theme}\n</body>\n</html>\n')

def shots(up,a,b,alt,w=(1280,800),lw=None):
    lw=lw or w
    return (f'<img loading="lazy" class="shot shot--dark" src="{up}img/{a}" alt="{alt}" width="{w[0]}" height="{w[1]}">'
            f'<img loading="lazy" class="shot shot--light" src="{up}img/{b}" alt="{alt}" width="{lw[0]}" height="{lw[1]}">')

def index(lang):
    t=lambda en,pt: en if lang=='en' else pt
    up='' if lang=='en' else '../'
    cvs=[('en',up+'cv/samuel-freitas-resume-en.pdf',t('Résumé EN (PDF)','Currículo EN (PDF)')),('pt-BR',up+'cv/samuel-freitas-curriculo-pt.pdf',t('Résumé PT (PDF)','Currículo PT (PDF)'))]
    if lang=='pt': cvs.reverse()
    cvlinks=''.join(f'<a class="btn" href="{u}" hreflang="{h}" download>{x}</a>' for h,u,x in cvs)
    alt=t('Geocoder screen comparing solvers on a map','Tela do Geocoder comparando solvers no mapa')
    svg=SVG.replace('Mapa ilustrativo com pontos de GPS e a posição estimada',t('Illustrative map with GPS points and the estimated position','Mapa ilustrativo com pontos de GPS e a posição estimada'))
    msgs={'mediana':t('The median resists far-off points','A mediana resiste aos pontos distantes'),
          'dbscan':t('DBSCAN uses only the densest group','O DBSCAN usa só o grupo mais denso'),
          'media':t('The mean is pulled by far-off points','A média é puxada pelos pontos distantes')}
    ask=t('Where is the delivery really? Made-up data.','Onde fica a entrega de verdade? Dados inventados.')
    hero=(f'<div class="container hero"><div><h1>{t("Software engineer.","Engenheiro de software.")}</h1>'
      f'<p class="lead">{t("Backend, maps, computer vision and mobile: I like to understand the problem, measure it and only then choose the solution. Currently, event-driven integrations for logistics.","Backend, mapas, visão computacional e mobile: gosto de entender o problema, medir e só então escolher a solução. Atualmente, integrações orientadas a eventos para logística.")}</p>'
      f'<div class="actions"><a class="btn btn--primary" href="#{t("projects","projetos")}">{t("See projects","Ver projetos")}</a></div><div class="actions actions--cv">{cvlinks}</div></div>'
      f'<figure class="well">{svg}<div class="solvers" role="group" aria-label="{t("Choose the solver","Escolha o solver")}">'
      f'<button type="button" class="btn" data-s="mediana" aria-pressed="true">{t("Median","Mediana")}</button><button type="button" class="btn" data-s="dbscan" aria-pressed="false">DBSCAN</button><button type="button" class="btn" data-s="media" aria-pressed="false">{t("Mean","Média")}</button><output class="readout">x 290, y 203</output></div>'
      f'<figcaption><p class="note">{msgs["mediana"]}. {ask}</p><div class="origin">'
      f'<p>{t("This map is a simplified illustration of Geocoder, my open source project. A delivery in a large place gets many GPS records for the same door, and some are wrong. Each red dot is one record and the blue one is the estimate.","Este mapa é uma ilustração simplificada do Geocoder, meu projeto open source. Uma entrega em um lugar grande acumula várias anotações de GPS para a mesma porta, e algumas estão erradas. Cada ponto vermelho é uma anotação e o azul é a estimativa.")}</p>'
      f'<p>{t("The real service compares nine methods on the same points.","O serviço real compara nove métodos sobre os mesmos pontos.")}</p>'
      f'<a class="text-link" href="geocoder.html">{t("Read the case study","Ler o estudo de caso")}</a><a class="text-link" href="{GH}/sf-location-geocoder">{t("Code on GitHub","Código no GitHub")}</a></div></figcaption></figure></div>')
    geo=(f'<article class="project">{shots(up,"geocoder.png","geocoder-light.png",alt)}<div class="case"><h3>Geocoder</h3>'
      f'<p>{t("Finds the right delivery point from a history of noisy GPS coordinates.","Encontra o ponto de entrega certo a partir de um histórico de coordenadas de GPS com erro.")}</p>'
      f'<p class="facts">{t("Nine solvers compared side by side.","Nove solvers comparados lado a lado.")}</p><p class="stack">Kotlin, Spring WebFlux, Apache Camel, Vue 3</p>'
      f'<a class="text-link" href="geocoder.html">{t("Read the case study","Ler o estudo de caso")}</a><br><a class="text-link" href="{MEDIUM}/estimating-location-from-noisy-gps-coordinates-61ab94f1a281">{t("Article: GPS estimation","Artigo: estimativa por GPS (em inglês)")}</a><br><a class="text-link" href="{MEDIUM}/hexagonal-architecture-in-kotlin-pluggable-algorithms-behind-a-pure-domain-bc4a704a5e4d">{t("Article: hexagonal architecture","Artigo: arquitetura hexagonal (em inglês)")}</a><br><a class="text-link" href="{GH}/sf-location-geocoder">{t("Code on GitHub","Código no GitHub")}</a></div></article>')
    route=(f'<article class="project">{shots(up,"route.jpg","route-light.jpg",t("Route with four stops in Fortaleza","Rota com quatro paradas em Fortaleza"),lw=(800,500))}<div class="case"><h3>Route Pathing</h3>'
      f'<p>{t("Route, time and distance for car, motorcycle and truck, with areas to avoid.","Caminho, tempo e distância para carro, moto e caminhão, com zonas a evitar.")}</p>'
      f'<p class="stack">Kotlin, PostGIS, Redis, Vue 3, SwiftUI</p><a class="text-link" href="{GH}/sf-route-pathing">{t("Code on GitHub","Código no GitHub")}</a></div></article>')
    j2=(f'<article class="project">{shots(up,"json.png","json-light.png",t("Spec Studio debugger","Depurador do Spec Studio"),w=(2560,1600))}<div class="case"><h3>json2json</h3>'
      f'<p>{t("Turns one JSON into another from a specification, with a web studio to debug it.","Transforma um JSON em outro a partir de uma especificação, com um estúdio web para depurar.")}</p>'
      f'<p class="stack">Kotlin, JSONPath, PostgreSQL, React</p><a class="text-link" href="{MEDIUM}/turning-one-json-into-another-with-a-spec-not-code-72b517d2eafc">{t("Read the article","Ler o artigo (em inglês)")}</a><br><a class="text-link" href="{GH}/sf-json-2-json">{t("Code on GitHub","Código no GitHub")}</a></div></article>')
    sort=(f'<article class="project project--after">{shots(up,"parallel-sort.png","parallel-sort-light.png",t("Parallel sort demo screen","Tela da demonstração de ordenação paralela"))}<div class="case"><h3>Parallel Sort</h3>'
      f'<p>{t("A linked list sorted in parallel, with a demo of the operating system concepts behind it.","Uma lista encadeada ordenada em paralelo, com uma demonstração dos conceitos de sistemas operacionais por trás.")}</p>'
      f'<p class="facts">{t("About 5 times faster with 8 threads on a million numbers.","Cerca de 5 vezes mais rápida com 8 threads em um milhão de números.")}</p><p class="stack">Kotlin, ForkJoinPool, Docker</p>'
      f'<a class="text-link" href="parallel-sort.html">{t("Read the case study","Ler o estudo de caso")}</a><br><a class="text-link" href="{MEDIUM}/when-more-threads-made-my-sort-slower-424e83d14547">{t("Read the article","Ler o artigo (em inglês)")}</a><br><a class="text-link" href="https://samuelfreitasdev.github.io/so-parallel-sort/">{t("Try the demo","Ver a demonstração")}</a><br><a class="text-link" href="{GH}/so-parallel-sort">{t("Code on GitHub","Código no GitHub")}</a></div></article>')
    projects=(f'<section class="section" id="{t("projects","projetos")}"><div class="container"><div class="head"><h2>{t("Projects","Projetos")}</h2></div>{geo}<div class="duo">{route}{j2}</div>{sort}</div></section>')
    skills=[
      (t('Backend and architecture','Backend e arquitetura'),t('Go, Kotlin, Java, C#, TypeScript and Python. Microservices, event-driven design, Kafka, JSON Schema, REST and GraphQL.','Go, Kotlin, Java, C#, TypeScript e Python. Microsserviços, arquitetura orientada a eventos, Kafka, JSON Schema, REST e GraphQL.')),
      (t('AWS and operations','AWS e operação'),t('AWS, Docker, Terraform and CI/CD. OpenTelemetry, Prometheus and Grafana.','AWS, Docker, Terraform e CI/CD. OpenTelemetry, Prometheus e Grafana.')),
      (t('Data and algorithms','Dados e algoritmos'),t('PostgreSQL, MongoDB, Redis, DynamoDB, Oracle and Cassandra. Location estimation, computer vision and neural networks.','PostgreSQL, MongoDB, Redis, DynamoDB, Oracle e Cassandra. Estimativa de localização, visão computacional e redes neurais.')),
      (t('Native mobile','Mobile nativo'),t('More than 100 Android apps published in Java, Kotlin and C++. Android and iOS apps with augmented reality.','Mais de 100 apps Android publicados em Java, Kotlin e C++. Apps Android e iOS com realidade aumentada.'))]
    dl=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in skills)
    def tl(i,title,rows):
        lis=''
        for a,b,c,*degree in rows:
            head=f'<div><h4>{a}</h4><p class="degree">{degree[0]}</p></div>' if degree else f'<h4>{a}</h4>'
            lis+=f'<li>{head}<p>{b}</p><small>{c}</small></li>'
        return f'<h3 class="group" id="{i}">{title}</h3><ul class="timeline" aria-labelledby="{i}">{lis}</ul>'
    prof=tl('professional',t('Professional experience','Experiência profissional'),[
      (t('Descartes Systems Group (formerly Greenmile)','Descartes Systems Group (antiga Greenmile)'),t('Senior software engineer on a multi-tenant integration platform built on Kafka.','Engenheiro de software sênior em uma plataforma de integração multi-tenant sobre Kafka.'),t('2017 to now','2017 até hoje')),
      (t('Freelance','Autônomo'),t('Native Android apps and their REST backends.','Aplicativos Android nativos e os backends REST deles.'),t('2016 to 2018','2016 a 2018')),
      (t('iFactory Solutions (now OSF Digital)','iFactory Solutions (hoje OSF Digital)'),t('Software house, full-stack and mobile across several projects. Among the largest, HyattConnect, a US hotel chain intranet with 150,000 accesses a day. Also a Caixa Seguros system with 100,000 a day.','Fábrica de software, fullstack e mobile em vários projetos. Entre os maiores, o HyattConnect, intranet de uma rede hoteleira dos EUA com 150.000 acessos por dia. Também um sistema da Caixa Seguros com 100.000 por dia.'),t('2010 to 2017','2010 a 2017'))])
    uni=t('Federal University of Ceará','Universidade Federal do Ceará')
    acad=tl('academic',t('Academic experience','Experiência acadêmica'),[
      (uni,t("Chest radiograph classification with convolutional neural networks.","Classificação de radiografias de tórax com redes neurais convolucionais.")+f'<br><a class="text-link" href="chest-xray.html">{t("Read the article","Ler o artigo")}</a>',t('2019 to 2022','2019 a 2022'),t("Master's in Computer Science","Mestrado em Ciência da Computação")),
      (uni,t("Thesis in computer vision with OpenCV: counting the value of coins in images, with neural networks and decision trees (over 90% accuracy with the trees).","Monografia em visão computacional com OpenCV: valor total de moedas em imagens, com redes neurais e árvores de decisão (mais de 90% de acerto com as árvores).")+f'<br><a class="text-link" href="coin-counting.html">{t("Read the article","Ler o artigo")}</a>',t('2010 to 2014','2010 a 2014'),t("Bachelor's in Information Systems","Bacharelado em Sistemas de Informação"))])
    exp=(f'<section class="section" id="{t("experience","experiencia")}"><div class="container"><div class="head"><h2>{t("Experience","Experiência")}</h2><div><p class="lead">{t("Over 15 years, from apps to production infrastructure.","Mais de 15 anos, do aplicativo à infraestrutura em produção.")}</p></div></div><dl class="skills">{dl}</dl>'
      f'<p class="certs">{t("Oracle Certified Professional Java Programmer 6 and Web Component Developer 5. Portuguese (native), English (advanced).","Oracle Certified Professional Java Programmer 6 e Web Component Developer 5. Português nativo, inglês avançado.")}</p>{prof}{acad}</div></section>')
    def c(label,href,text): return f'<li><small>{label}</small><a class="text-link" href="{href}">{text}</a></li>'
    about=(f'<section class="section" id="{t("about","sobre")}"><div class="container about"><div><h2>{t("About me","Sobre mim")}</h2>'
      f'<p class="lead">{t("I live in Quixadá, Brazil (UTC-3), and work remotely with a team spread across five countries.","Moro em Quixadá, no Ceará (UTC-3), e trabalho remoto com um time espalhado por cinco países.")}</p>'
      f'<p>{t("On hard problems I reproduce the scenario in a local lab, measure each component and write an RFC so the team can decide together.","Em problemas difíceis, reproduzo o cenário em um laboratório local, meço cada componente e escrevo uma RFC para o time decidir junto.")}</p>'
      f'<p class="actions">{cvlinks}</p></div><ul class="contact">'
      +c('E-mail','mailto:'+EMAIL,EMAIL)+c('LinkedIn','https://www.linkedin.com/in/fresamuel','linkedin.com/in/fresamuel')
      +c('GitHub',GH,'github.com/samuelfreitasdev')+c('Medium',MEDIUM,'medium.com/@fresamuel')+'</ul></div></section>')
    data=','.join(f'{k}:{{x:{x},y:{y},t:"{msgs[k]}"}}' for k,x,y in [('mediana',290,203),('dbscan',276,200),('media',349,218)])
    js=('<script>{const S={'+data+'};document.querySelectorAll("[data-s]").forEach(b=>b.addEventListener("click",()=>{const v=S[b.dataset.s];document.querySelectorAll("[data-s]").forEach(o=>o.setAttribute("aria-pressed",o===b));'
        'for(const e of document.querySelectorAll(".ring,.pin")){e.setAttribute("cx",v.x);e.setAttribute("cy",v.y)}const [a,c]=document.querySelectorAll(".cross");a.setAttribute("x1",v.x);a.setAttribute("x2",v.x);c.setAttribute("y1",v.y);c.setAttribute("y2",v.y);'
        f'document.querySelector(".readout").textContent=`x ${{v.x}}, y ${{v.y}}`;document.querySelector(".note").textContent=v.t+". {ask}"}}))}}</script>')
    return page(lang,'index.html',t('Samuel Freitas: senior software engineer, Kotlin, Go and event-driven architecture','Samuel Freitas: engenheiro de software sênior, Kotlin, Go e arquitetura orientada a eventos'),
      t('Senior software engineer: event-driven architecture, system integration, backend and maps.','Engenheiro de software sênior: arquitetura orientada a eventos, integração de sistemas, backend e mapas.'),
      hero+'\n'+projects+'\n'+exp+'\n'+about,js)

def case(lang):
    t=lambda en,pt: en if lang=='en' else pt
    up='' if lang=='en' else '../'
    n=lambda v: v if lang=='en' else v.replace('.',',')
    def sec(h,inner): return f'<section class="section"><div class="container story"><h2>{h}</h2><div>{inner}</div></div></section>'
    def table(cap,head,rows):
        th=''.join(f'<th scope="col">{x}</th>' for x in head)
        tr=''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join(f'<td>{x}</td>' for x in r[1:])+'</tr>' for r in rows)
        return f'<div class="table-wrap" tabindex="0" role="region" aria-label="{cap}"><table><caption>{cap}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
    intro=(f'<div class="container intro"><h1>{t("Geocoder: finding the right door","Geocoder: achando a porta certa")}</h1>'
      f'<p class="lead">{t("A case study on estimating a location from GPS coordinates when some of them are simply wrong.","Um estudo de caso sobre estimar um local a partir de coordenadas de GPS quando algumas estão simplesmente erradas.")}</p></div>')
    problem=sec(t('The problem','O problema'),
      f'<p>{t("Six coordinates were recorded for the same front door. Five agree within a few metres and one is about 70 metres away. The plain average lands about 11 metres from the five good points.","Seis coordenadas foram anotadas para a mesma porta. Cinco concordam com poucos metros de diferença e uma está a cerca de 70 metros. A média simples cai a uns 11 metros dos cinco pontos bons.")}</p>'
      f'<figure><img class="shot" src="{up}img/geocoder-outlier-map.png" width="2400" height="1500" alt="{t("Map with five good points, one wrong point and the average dragged away","Mapa com cinco pontos bons, um errado e a média arrastada para longe")}"><figcaption class="note">{t("Illustrative points on a real campus, not real deliveries. Map © OpenStreetMap contributors.","Pontos ilustrativos em um campus real, não são entregas reais. Mapa © colaboradores do OpenStreetMap.")}</figcaption></figure>')
    solvers=sec(t('Nine solvers, three ideas','Nove solvers, três ideias'),
      '<dl class="skills">'
      f'<div><dt>{t("Count who agrees","Contar quem concorda")}</dt><dd>RANSAC, DBSCAN, KDE.</dd></div>'
      f'<div><dt>{t("Model the uncertainty","Modelar a incerteza")}</dt><dd>GMM, Markov, bootstrap.</dd></div>'
      f'<div><dt>{t("Search for the best place","Procurar o melhor lugar")}</dt><dd>{t("Geometric median, particle swarm, simulated annealing.","Mediana geométrica, enxame de partículas, simulated annealing.")}</dd></div></dl>')
    res=[('GMM','2.5','1.1','10.4'),('RANSAC','3.4','1.2','12.8'),(t('Geometric median','Mediana geométrica'),'3.9','2.3','14.0'),('Bootstrap','4.0','2.3','14.0'),(t('Particle swarm','Enxame de partículas'),'4.3','1.5','17.3'),('Simulated annealing','4.3','1.5','17.3'),('DBSCAN','4.5','1.6','17.7'),('Markov','11.8','2.1','89.6'),('KDE','12.2','5.2','87.2')]
    kinds=[(t('Clean','Limpo'),'3','GMM',n('0.5 m')),(t('Two entrances','Duas entradas'),'2',t('DBSCAN, KDE, GMM, RANSAC','DBSCAN, KDE, GMM, RANSAC'),n('0.6 m')),(t('Outliers','Pontos muito errados'),'4',t('Annealing, particle swarm','Annealing, enxame de partículas'),n('1.2 m')),(t('High noise','Ruído alto'),'3','GMM, RANSAC',n('2.2 m')),(t('Elongated','Alongado'),'2','Markov',n('3.5 m')),(t('Few points','Poucos pontos'),'1','RANSAC, DBSCAN, GMM',n('10.4 m'))]
    results=sec(t('What the measurement shows','O que a medição mostra'),
      f'<p>{t("Every solver runs on 15 synthetic cases whose true location is known. The error is the distance from the answer to that location.","Cada solver roda em 15 casos sintéticos cuja localização certa é conhecida. O erro é a distância entre a resposta e essa localização.")}</p>'
      +table(t('Error over the 15 cases, in metres','Erro nos 15 casos, em metros'),['Solver',t('Mean','Média'),t('Median','Mediana'),t('Worst','Pior')],[[a]+[n(x) for x in r] for a,*r in res])
      +f'<p>{t("No solver wins everywhere. Markov is the best on elongated places and fails badly with two entrances (72 m), so the service looks at the shape of the points and suggests a solver for that kind.","Nenhum solver vence em tudo. O Markov é o melhor em lugares alongados e vai muito mal com duas entradas (72 m), por isso o serviço olha o formato dos pontos e sugere um solver para aquele tipo.")}</p>'
      +table(t('Lowest mean error by kind of problem','Menor erro médio por tipo de problema'),[t('Kind','Tipo'),t('Cases','Casos'),'Solver',t('Error','Erro')],kinds))
    arch=sec(t('How it is built','Como foi construído'),
      f'<p>{t("Hexagonal architecture with one Gradle module per role. The core knows no framework, and each solver is its own module behind a single interface, so adding one does not touch the others.","Arquitetura hexagonal com um módulo Gradle por papel. O núcleo não conhece nenhum framework, e cada solver é um módulo próprio atrás de uma única interface, então adicionar um não mexe nos outros.")}</p><p class="stack">Kotlin, Spring Boot (WebFlux), Apache Camel, jOOQ, PostgreSQL, Vue 3, Leaflet</p>'
      +shots(up,"geocoder.png","geocoder-light.png",t('Geocoder screen comparing solvers on a map','Tela do Geocoder comparando solvers no mapa')))
    limits=sec(t('Limits','Limites'),f'<p>{t("The cases are generated by the project, not taken from real deliveries, so the numbers compare methods and are not the accuracy to expect in production. Some solvers use random draws, so their results vary between runs.","Os casos são gerados pelo projeto, não vêm de entregas reais, então os números comparam os métodos e não são a precisão esperada em produção. Alguns solvers usam sorteio, por isso o resultado varia entre execuções.")}</p>')
    more=sec(t('Read more','Leia mais'),
      f'<ul class="contact"><li><small>Medium</small><a class="text-link" href="{M1}" hreflang="en">{t("Estimating location from noisy GPS coordinates","Estimating location from noisy GPS coordinates (em inglês)")}</a></li>'
      f'<li><small>Medium</small><a class="text-link" href="{M2}" hreflang="en">{t("Hexagonal architecture in Kotlin","Hexagonal architecture in Kotlin (em inglês)")}</a></li>'
      f'<li><small>GitHub</small><a class="text-link" href="{GH}/sf-location-geocoder">sf-location-geocoder</a></li></ul>')
    return page(lang,'geocoder.html',t('Geocoder case study, GPS location estimation in Kotlin: Samuel Freitas','Estudo de caso do Geocoder, estimativa de localização GPS em Kotlin: Samuel Freitas'),
      t('Nine location estimators for noisy GPS coordinates, measured side by side.','Nove estimadores de localização para coordenadas de GPS com erro, medidos lado a lado.'),
      '\n'.join([intro,problem,solvers,results,arch,limits,more]))

def case_sort(lang):
    t=lambda en,pt: en if lang=='en' else pt
    up='' if lang=='en' else '../'
    n=lambda v: v if lang=='en' else v.replace('.',',')
    repo=GH+'/so-parallel-sort'
    demo='https://samuelfreitasdev.github.io/so-parallel-sort/'
    def sec(h,inner): return f'<section class="section"><div class="container story"><h2>{h}</h2><div>{inner}</div></div></section>'
    def table(cap,head,rows):
        th=''.join(f'<th scope="col">{x}</th>' for x in head)
        tr=''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join(f'<td>{x}</td>' for x in r[1:])+'</tr>' for r in rows)
        return f'<div class="table-wrap" tabindex="0" role="region" aria-label="{cap}"><table><caption>{cap}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
    alt=t('Demo screen: ten reader threads, four sorting threads and a time chart','Tela da demonstração: dez threads lendo, quatro ordenando e um gráfico de tempo')
    intro=(f'<div class="container intro"><h1>{t("Parallel sort: when more threads made it slower","Ordenação paralela: quando mais threads deixavam mais lento")}</h1>'
      f'<p class="lead">{t("A case study on a 2019 operating systems assignment, measured again and fixed.","Um estudo de caso sobre um trabalho de sistemas operacionais de 2019, medido de novo e corrigido.")}</p>'
      f'<p class="actions"><a class="btn btn--primary" href="{demo}">{t("Try the demo","Ver a demonstração")}</a></p></div>')
    problem=sec(t('The problem','O problema'),
      f'<p>{t("Read numbers from ten files with ten threads into one linked list, sort it in parallel and measure the time with 1 to 20 threads.","Ler números de dez arquivos com dez threads para uma única lista encadeada, ordenar em paralelo e medir o tempo com 1 a 20 threads.")}</p>'
      f'<p>{t("Measuring the original code showed that the parallel part did not work: with 20 threads and 110,011 numbers it took 186.7 ms, against 16.7 ms with one.","Ao medir o código original, a parte paralela não funcionava: com 20 threads e 110.011 números levava 186,7 ms, contra 16,7 ms com uma.")}</p>'
      +shots(up,"parallel-sort.png","parallel-sort-light.png",alt))
    fixes=sec(t('Three causes, three fixes','Três causas, três correções'),
      '<dl class="skills">'
      f'<div><dt>{t("Too many tasks","Tarefas demais")}</dt><dd>{t("The number of threads was really the depth of the split, so with 20 the list was split down to single numbers, more than a hundred thousand tasks. Now a pool has exactly that many threads and small pieces are sorted in sequence.","O número de threads era na verdade a profundidade da divisão, então com 20 a lista era dividida até sobrar um número só, mais de cem mil tarefas. Agora um pool tem exatamente essa quantidade de threads e pedaços pequenos são ordenados em sequência.")}</dd></div>'
      f'<div><dt>{t("Stack overflow","Estouro de pilha")}</dt><dd>{t("The merge called itself once per number. It is now a loop.","A intercalação chamava a si mesma uma vez por número. Agora é um laço.")}</dd></div>'
      f'<div><dt>{t("Serial last step","Último passo serial")}</dt><dd>{t("The final merge ran on one thread. A list has no random access, so each sorted piece keeps a sample of one node in 512, used to cut both lists at the same values and merge the ranges in parallel.","A intercalação final rodava em uma thread. Uma lista não tem acesso aleatório, então cada pedaço ordenado guarda uma amostra de um nó a cada 512, usada para cortar as duas listas nos mesmos valores e intercalar as faixas em paralelo.")}</dd></div></dl>')
    res=[('1','0.76','13.2','204'),('2','0.69','7.7','105'),('4','0.60','5.0','58'),('8','0.70','4.1','41'),('20','0.78','4.7','42')]
    results=sec(t('What the measurement shows','O que a medição mostra'),
      table(t('Sorting time in milliseconds, 8-core machine, median of 11 runs','Tempo de ordenação em milissegundos, máquina com 8 núcleos, mediana de 11 execuções'),
        ['Threads',t('10,000','10.000'),t('110,011','110.011'),t('1,000,000','1.000.000')],[[a]+[n(x) for x in r] for a,*r in res])
      +f'<p>{t("With 10,000 numbers, threads bring nothing: the list is too small to pay for starting them. With a million, 8 threads are about 5 times faster than one, and going beyond the number of cores does not help.","Com 10.000 números, as threads não trazem nada: a lista é pequena demais para compensar o custo de iniciá-las. Com um milhão, 8 threads são cerca de 5 vezes mais rápidas que uma, e passar do número de núcleos não ajuda.")}</p>'
      +f'<p>{t("Copying the numbers to an array, sorting it with the Java library and building the list again took 17 ms for a million numbers with 8 threads, against 41 ms for the list. The assignment requires a linked list, so it stays, but this is what it costs: following pointers is expensive for the processor cache.","Copiar os números para um array, ordenar com a biblioteca do Java e montar a lista de novo levou 17 ms para um milhão de números com 8 threads, contra 41 ms da lista. O enunciado exige lista encadeada, então ela fica, mas é isto que custa: seguir ponteiros sai caro para o cache do processador.")}</p>')
    reading=sec(t('Removing the lock made it slower','Tirar o lock deixou mais lento'),
      f'<p>{t("To fill the list, ten threads insert at its head. Removing the lock and using compare-and-set was the slowest option: every thread competes for the same reference, and in a separate measurement with 10 threads it failed about 3.9 times per number before succeeding. Sharing less is what helped.","Para preencher a lista, dez threads inserem no início dela. Tirar o lock e usar compare-and-set foi a opção mais lenta: todas as threads disputam a mesma referência e, em uma medição à parte com 10 threads, ele falhou cerca de 3,9 vezes por número antes de conseguir. O que ajudou foi compartilhar menos.")}</p>'
      +table(t('Time for 10 threads to insert 1,000,000 numbers into one list, median of 11 runs','Tempo para 10 threads inserirem 1.000.000 de números em uma lista, mediana de 11 execuções'),
        [t('Strategy','Estratégia'),t('Time','Tempo')],
        [[t('One list per thread','Uma lista por thread'),n('0.89')+' ms'],
         [t('One lock per number','Um lock por número'),'20 ms'],
         [t('Producer and consumer','Produtor e consumidor'),'74 ms'],
         [t('Compare-and-set, no lock','Compare-and-set, sem lock'),'336 ms']]))
    concepts=sec(t('Operating system concepts','Conceitos de sistemas operacionais'),
      f'<p>{t("Threads and shared memory, a race condition and the lock that prevents it, join, a thread pool with work stealing and the limits described by Amdahl. The demo shows the reading with and without the lock, and each concept links to the lines of code that apply it.","Threads e memória compartilhada, uma condição de corrida e o lock que a evita, join, um pool de threads com roubo de tarefas e os limites descritos por Amdahl. A demonstração mostra a leitura com e sem lock, e cada conceito aponta para as linhas do código que o aplicam.")}</p>')
    arch=sec(t('How it is built','Como foi construído'),
      f'<p>{t("Kotlin on the JDK fork/join framework, with no web framework: the demo uses the HTTP server of the JDK and a single HTML page, published as a static site that replays recorded runs. Unit, integration and concept tests run on every pull request, and Docker and a Makefile run it locally.","Kotlin sobre o fork/join do JDK, sem framework web: a demonstração usa o servidor HTTP do JDK e uma única página HTML, publicada como site estático que reproduz execuções gravadas. Testes unitários, de integração e de conceitos rodam em cada pull request, e Docker com um Makefile executam tudo localmente.")}</p><p class="stack">Kotlin, ForkJoinPool, JUnit, Docker, GitHub Actions</p>')
    limits=sec(t('Limits','Limites'),f'<p>{t("The timings come from one machine and random numbers, so they compare versions and are not a general benchmark. The demo pauses the threads on purpose so they can be followed, and forces the bad order when the lock is off.","Os tempos vêm de uma máquina e de números aleatórios, então comparam versões e não são um benchmark geral. A demonstração pausa as threads de propósito para dar para acompanhar, e força a ordem ruim quando o lock está desligado.")}</p>')
    more=sec(t('Read more','Leia mais'),
      f'<ul class="contact"><li><small>{t("Demo","Demonstração")}</small><a class="text-link" href="{demo}">so-parallel-sort</a></li>'
      f'<li><small>{t("Concepts and references","Conceitos e referências")}</small><a class="text-link" href="{repo}/blob/master/docs/os-concepts{t("",".pt-BR")}.md">{t("Operating system concepts","Conceitos de sistemas operacionais")}</a></li>'
      f'<li><small>{t("Article","Artigo")}</small><a class="text-link" href="{MEDIUM}/when-more-threads-made-my-sort-slower-424e83d14547">{t("When more threads made my sort slower","When More Threads Made My Sort Slower (em inglês)")}</a></li>'
      f'<li><small>GitHub</small><a class="text-link" href="{repo}">so-parallel-sort</a></li></ul>')
    return page(lang,'parallel-sort.html',t('Parallel merge sort case study in Kotlin: Samuel Freitas','Estudo de caso de merge sort paralelo em Kotlin: Samuel Freitas'),
      t('A parallel sort that got slower with more threads, measured and fixed.','Uma ordenação paralela que ficava mais lenta com mais threads, medida e corrigida.'),
      '\n'.join([intro,problem,fixes,results,reading,concepts,arch,limits,more]))

REFS=[
 ('WANG, X. et al.','ChestX-ray8: Hospital-scale Chest X-ray Database and Benchmarks on Weakly-Supervised Classification and Localization of Common Thorax Diseases','CVPR, 2017','https://arxiv.org/abs/1705.02315'),
 ('COHEN, J. P. et al.','COVID-19 Image Data Collection: Prospective Predictions Are the Future','arXiv:2006.11988, 2020','https://arxiv.org/abs/2006.11988'),
 ('RAJPURKAR, P. et al.','CheXNet: Radiologist-Level Pneumonia Detection on Chest X-Rays with Deep Learning','arXiv:1711.05225, 2017','https://arxiv.org/abs/1711.05225'),
 ('RAJPURKAR, P. et al.','Deep learning for chest radiograph diagnosis: A retrospective comparison of the CheXNeXt algorithm to practicing radiologists','PLOS Medicine, 2018','https://doi.org/10.1371/journal.pmed.1002686'),
 ('IRVIN, J. et al.','CheXpert: A Large Chest Radiograph Dataset with Uncertainty Labels and Expert Comparison','AAAI, 2019','https://arxiv.org/abs/1901.07031'),
 ('NARIN, A.; KAYA, C.; PAMUK, Z.','Automatic Detection of Coronavirus Disease (COVID-19) Using X-ray Images and Deep Convolutional Neural Networks','arXiv:2003.10849, 2020','https://arxiv.org/abs/2003.10849'),
 ('PUNN, N. S.; AGARWAL, S.','Automated diagnosis of COVID-19 with limited posteroanterior chest X-ray images using fine-tuned deep neural networks','Applied Intelligence, 2020','https://arxiv.org/abs/2004.11676'),
 ('ZECH, J. R. et al.','Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs: A cross-sectional study','PLOS Medicine, 2018','https://doi.org/10.1371/journal.pmed.1002683'),
 ('DEGRAVE, A. J.; JANIZEK, J. D.; LEE, S.-I.','AI for radiographic COVID-19 detection selects shortcuts over signal','Nature Machine Intelligence, 2021','https://doi.org/10.1038/s42256-021-00338-7'),
 ('ROBERTS, M. et al.','Common pitfalls and recommendations for using machine learning to detect and prognosticate for COVID-19 using chest radiographs and CT scans','Nature Machine Intelligence, 2021','https://doi.org/10.1038/s42256-021-00307-0'),
 ('OAKDEN-RAYNER, L.','Exploring large scale public medical image datasets','arXiv:1907.12720, 2019','https://arxiv.org/abs/1907.12720'),
 ('ABADI, M. et al.','TensorFlow: A system for large-scale machine learning','arXiv:1605.08695, 2016','https://arxiv.org/abs/1605.08695'),
 ('SRIVASTAVA, N. et al.','Dropout: A Simple Way to Prevent Neural Networks from Overfitting','Journal of Machine Learning Research, 2014','https://jmlr.org/papers/v15/srivastava14a.html'),
 ('KINGMA, D. P.; BA, J.','Adam: A Method for Stochastic Optimization','ICLR, 2015','https://arxiv.org/abs/1412.6980'),
 ('RAGHU, M. et al.','Transfusion: Understanding Transfer Learning for Medical Imaging','NeurIPS, 2019','https://arxiv.org/abs/1902.07208'),
 ('SAITO, T.; REHMSMEIER, M.','The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets','PLOS ONE, 2015','https://doi.org/10.1371/journal.pone.0118432'),
 ('RIBEIRO, M. T.; SINGH, S.; GUESTRIN, C.','"Why Should I Trust You?": Explaining the Predictions of Any Classifier','arXiv:1602.04938, 2016','https://arxiv.org/abs/1602.04938'),
 ('SELVARAJU, R. R. et al.','Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization','arXiv:1610.02391, 2016','https://arxiv.org/abs/1610.02391')]

def case_xray(lang):
    t=lambda en,pt: en if lang=='en' else pt
    up='' if lang=='en' else '../'
    n=lambda v: v if lang=='en' else v.replace('.',',')
    def sec(h,inner): return f'<section class="section"><div class="container story"><h2>{h}</h2><div>{inner}</div></div></section>'
    def p(en,pt): return f'<p>{t(en,pt)}</p>'
    def items(tag,rows): return f'<{tag}>'+''.join(f'<li>{t(en,pt)}</li>' for en,pt in rows)+f'</{tag}>'
    def table(cap,head,rows):
        th=''.join(f'<th scope="col">{x}</th>' for x in head)
        tr=''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join(f'<td>{x}</td>' for x in r[1:])+'</tr>' for r in rows)
        return f'<div class="table-wrap" tabindex="0" role="region" aria-label="{cap}"><table><caption>{cap}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
    def img(name,w,h,alt,cls='shot'): return f'<img loading="lazy" class="{cls}" src="{up}img/{name}" width="{w}" height="{h}" alt="{alt}">'

    intro=(f'<div class="container intro"><h1>{t("Classifying chest radiographs with neural networks","Classificação de radiografias de tórax com redes neurais")}</h1>'
      f'<p class="lead">{t("Based on my master’s dissertation in Computer Science, built as a proof of concept at the Federal University of Ceará (Quixadá campus), supervised by Prof. Dr. Paulyne Matthews Jucá and approved on 29 November 2022.","Baseado na minha dissertação de mestrado em Computação, desenvolvida como prova de conceito na Universidade Federal do Ceará (campus Quixadá), com orientação da Profa. Dra. Paulyne Matthews Jucá e aprovada em 29 de novembro de 2022.")}</p></div>')
    summary=sec(t('Summary','Resumo'),
      p('This article describes a system that classifies chest radiographs into 12 findings, with a convolutional neural network trained on two public datasets and a web interface to use the model. On the test set the model reached an overall AUC of 0.84 and 86% recall, with only 24% precision. Besides the system, the text discusses why these numbers must be read with caution.',
        'Este artigo descreve um sistema que classifica radiografias de tórax em 12 achados, com uma rede neural convolucional treinada em duas bases públicas e uma interface web para usar o modelo. No teste, o modelo obteve AUC global de 0,84 e sensibilidade de 86%, com precisão de apenas 24%. Além do sistema, o texto discute por que esses números devem ser lidos com cautela.')
      +f'<p class="note">{t("The model details and results here come from my own experiments recorded in a notebook. In some points they differ from the dissertation text.","Os detalhes do modelo e os resultados apresentados aqui vêm de testes meus registrados em notebook. Em alguns pontos, eles diferem do texto da dissertação.")}</p>')
    problem=sec(t('The problem','O problema'),
      p('Chest radiography is used to investigate several respiratory diseases. I built a system that receives a radiograph and estimates the probability of findings such as COVID-19, pleural effusion, atelectasis and pneumothorax. The aim was to walk the whole path: from data to model, and from model to a web application.',
        'A radiografia de tórax é um exame usado na investigação de várias doenças respiratórias. Construí um sistema que recebe uma radiografia e estima a probabilidade de achados como COVID-19, derrame pleural, atelectasia e pneumotórax. O objetivo foi percorrer o caminho completo: dos dados ao modelo, e do modelo a uma aplicação web.')
      +'<figure><div class="trio">'
      +img('chest-xray-sample-1.png',500,500,t('Frontal chest radiograph','Radiografia de tórax em vista frontal'))
      +img('chest-xray-sample-2.png',500,500,t('Chest radiograph with sternal wires','Radiografia de tórax com fios de sutura no esterno'))
      +img('chest-xray-sample-3.png',500,500,t('Chest radiograph taken with a portable machine','Radiografia de tórax feita em equipamento portátil'))
      +f'</div><figcaption class="note">{t("Sample radiographs from the NIH Chest X-ray dataset. Quality, patient position and visible equipment vary a lot.","Exemplos de radiografias da base NIH Chest X-ray. A qualidade, a posição do paciente e a presença de equipamentos variam bastante.")}</figcaption></figure>'
      +p('The general goal was to implement a system that classifies chest radiographs, provisioned on a cloud architecture. The specific goals were:','O objetivo geral foi implementar um sistema para classificar radiografias de tórax, provisionado em uma arquitetura em nuvem. Os objetivos específicos foram:')
      +items('ul',[('identify image classification algorithms in the literature and choose the method;','identificar na literatura os algoritmos de classificação de imagens e escolher o método;'),
        ('build a model to detect diseases in chest radiographs;','elaborar um modelo para detectar doenças em radiografias de tórax;'),
        ('evaluate the model with the ROC curve and the area under it (AUC);','avaliar o modelo com a curva ROC e a área sob a curva (AUC);'),
        ('propose and implement a cloud architecture to train and run the model.','propor e implementar uma arquitetura em nuvem para treinar e executar o modelo.')]))
    related=sec(t('Related work','Trabalhos relacionados'),
      p('Large annotated datasets pushed the field forward. ChestX-ray8 gathered 108,948 radiographs from 32,717 patients, with eight labels automatically mined from text [1]. CheXNet, a 121-layer network, was trained on the extended version with 14 diseases, and its authors reported performance above the average radiologist at detecting pneumonia, measured by the F1 score [3]. In a later study, the CheXNeXt algorithm was compared with radiologists on several diseases, with results that varied by finding [4]. CheXpert added more than 224,000 radiographs and explicitly handled label uncertainty [5].',
        'A publicação de grandes bases anotadas impulsionou a área. A ChestX-ray8 reuniu 108.948 radiografias de 32.717 pacientes, com oito rótulos extraídos automaticamente de texto [1]. A CheXNet, uma rede de 121 camadas, foi treinada na versão ampliada, com 14 doenças, e seus autores relataram desempenho acima da média de radiologistas na detecção de pneumonia, medido pela métrica F1 [3]. Em um estudo posterior, o algoritmo CheXNeXt foi comparado a radiologistas em várias doenças, com resultados que variaram conforme o achado [4]. Já a CheXpert trouxe mais de 224 mil radiografias e tratou explicitamente a incerteza dos rótulos [5].')
      +p('The pandemic brought collections of COVID-19 images [2] and several studies that fine-tuned well-known networks for this task [6, 7].','Com a pandemia, surgiram coleções de imagens de COVID-19 [2] e vários estudos que ajustaram redes já conhecidas para essa tarefa [6, 7].')
      +p('The same literature shows that good numbers can mislead. Pneumonia models performed worse in hospitals other than the ones used for training and could tell which hospital an image came from [8]. COVID-19 models were found to rely on shortcuts tied to the origin of the images rather than to the disease [9]. A systematic review concluded that none of the COVID-19 models it analysed was ready for clinical use, because of methodological flaws or biases [10]. A visual review of a ChestX-ray14 sample also found labels that did not match the images well [11].',
        'A mesma literatura mostra que bons números podem enganar. Modelos para pneumonia tiveram desempenho pior em hospitais diferentes daqueles usados no treinamento e conseguiam identificar de qual hospital vinha a imagem [8]. Em modelos de COVID-19, foi observado o uso de atalhos ligados à origem das imagens, e não à doença [9]. Uma revisão sistemática concluiu que nenhum dos modelos de COVID-19 analisados estava pronto para uso clínico, por falhas de método ou vieses [10]. A análise visual de uma amostra da ChestX-ray14 também apontou rótulos que não correspondiam bem às imagens [11].')
      +p('I do not compare my numbers with those studies: datasets, tasks and evaluation protocols are different.','Não comparo meus números com os desses trabalhos: as bases, as tarefas e os protocolos de avaliação são diferentes.'))
    data=sec(t('The data','Os dados'),
      p('I combined two public sources:','Combinei duas fontes públicas:')
      +items('ul',[('<strong>NIH Chest X-ray</strong> (Wang et al., 2017), most of the images [1];','<strong>NIH Chest X-ray</strong> (Wang et al., 2017), a maior parte das imagens [1];'),
        ('<strong>COVID-19 Image Data Collection</strong> (Cohen et al., 2020), for the COVID-19 cases [2].','<strong>COVID-19 Image Data Collection</strong> (Cohen et al., 2020), para os casos de COVID-19 [2].')])
      +p('I removed CT scans, kept the categories with more examples and ended up with 12 classes: atelectasis, cardiomegaly, consolidation, COVID-19, pleural effusion, edema, emphysema, pleural thickening, infiltration, mass, nodule and pneumothorax.','Removi as tomografias, mantive as categorias com mais exemplos e fiquei com 12 classes: atelectasia, cardiomegalia, consolidação, COVID-19, derrame pleural, edema, enfisema, espessamento pleural, infiltração, massa, nódulo e pneumotórax.')
      +p('One image can have more than one finding, so this is a <strong>multi-label</strong> classification problem. After preprocessing, 2,540 images were used for training, 308 for validation and 249 for testing. The preprocessing steps were:','Uma mesma imagem pode ter mais de um achado, então o problema é de classificação <strong>multirrótulo</strong>. Depois do pré-processamento, foram usadas 2.540 imagens no treinamento, 308 na validação e 249 no teste. As etapas do pré-processamento foram:')
      +items('ol',[('Drop CT scans, keeping only radiographs.','Exclusão das tomografias, para manter apenas radiografias.'),
        ('Split the labels of each image into columns, one per finding.','Separação dos rótulos de cada imagem em colunas, uma por achado.'),
        ('Remove categories with few examples.','Remoção das categorias com poucos exemplos.'),
        ('Sample 6,100 records, giving more weight to images with more than one finding.','Amostragem de 6.100 registros, com peso maior para imagens com mais de um achado.'),
        ('Split randomly into training, validation and test, roughly stratified by the labels.','Divisão aleatória em treino, validação e teste, estratificada de forma aproximada pelos rótulos.'),
        ('Resize to 224 × 224 grayscale pixels and normalise each image (zero mean, unit standard deviation).','Redimensionamento para 224 × 224 pixels em tons de cinza e normalização de cada imagem (média zero e desvio padrão um).')])
      +p('NIH labels were automatically extracted from text [1], and there is evidence that part of them does not describe the image correctly [11]. This noise limits what any model trained on them can learn.','Os rótulos da base NIH foram extraídos de texto de forma automática [1], e há evidências de que parte deles não descreve corretamente a imagem [11]. Esse ruído limita o que qualquer modelo treinado nela consegue aprender.'))
    model=sec(t('The model','O modelo'),
      p('I used Python with TensorFlow [12] and Keras. The model is a simple convolutional neural network (CNN).','Usei Python com TensorFlow [12] e Keras. O modelo é uma rede neural convolucional (CNN) simples.')
      +table(t('Network and training setup','Configuração da rede e do treinamento'),[t('Stage','Etapa'),t('Setup','Configuração')],
        [[t('Input','Entrada'),t('224 × 224 grayscale image','Imagem 224 × 224 em tons de cinza')],
         [t('Convolutions','Convoluções'),t('3 blocks (16, 32 and 64 filters), with max pooling and 20% dropout','3 blocos (16, 32 e 64 filtros), com max pooling e dropout de 20%')],
         [t('Dense layer','Camada densa'),t('512 neurons','512 neurônios')],
         [t('Output','Saída'),t('12 neurons with sigmoid activation, one per finding','12 neurônios com ativação sigmoide, um por achado')],
         [t('Training','Treinamento'),t('Adam optimiser, binary cross-entropy loss and early stopping (patience of 5 epochs)','Otimizador Adam, perda binary crossentropy e parada antecipada (paciência de 5 épocas)')]])
      +p('The sigmoid output treats each finding as an independent question, so more than one can be reported for the same image. Dropout reduces overfitting by switching off neurons at random during training [13], and the Adam optimiser adapts the update rate of each parameter [14].','A saída sigmoide trata cada achado como uma pergunta independente, o que permite indicar mais de um na mesma imagem. O dropout reduz o sobreajuste ao desligar neurônios aleatoriamente durante o treinamento [13], e o otimizador Adam ajusta a taxa de atualização de cada parâmetro [14].')
      +p('The network has about 25.7 million parameters, almost all of them between the last convolution and the dense layer. I chose an architecture with few layers. Some studies show that lightweight models can match large pretrained networks on medical tasks [15], but I did not make that comparison here.','A rede tem cerca de 25,7 milhões de parâmetros, quase todos na ligação entre a última convolução e a camada densa. Optei por uma arquitetura com poucas camadas. Há estudos mostrando que modelos leves podem ter desempenho comparável ao de grandes redes pré-treinadas em tarefas médicas [15], mas não fiz essa comparação neste trabalho.')
      +p('To add variety to the images, I applied small rotations, shifts, zoom, shear and horizontal flipping. Training stopped at epoch 20, and the weights kept were those of epoch 15, with the lowest validation loss.','Para aumentar a variedade das imagens, apliquei pequenas rotações, deslocamentos, zoom, cisalhamento e espelhamento horizontal. O treinamento parou na 20ª época, e os pesos mantidos foram os da 15ª, a de menor perda na validação.')
      +table(t('Training progress','Evolução do treinamento'),[t('Epoch','Época'),t('Validation loss','Perda na validação'),t('Validation AUC','AUC na validação')],
        [[a,n(b),n(c)] for a,b,c in (('1','0.302','0.813'),('5','0.298','0.821'),('10','0.296','0.829'),(t('15 (kept)','15 (pesos mantidos)'),'0.282','0.836'),(t('20 (stop)','20 (parada)'),'0.285','0.842'))])
      +p('The gain across epochs was small. This suggests the model reached early the limit of what it could extract with this setup, or that the overall AUC is being driven by class frequency.','O ganho ao longo das épocas foi pequeno. Isso sugere que o modelo atingiu cedo o limite do que conseguia extrair com essa configuração, ou que o AUC global está sendo puxado pela frequência das classes.'))
    app=sec(t('The application','A aplicação'),
      p('I also built a web interface where you pick a radiograph and get the estimated probabilities. Classification runs in the browser, which lowers server cost. Because the model file was larger than 300 MB, it was converted to a format split into layers, easier to load over the web.','Além do modelo, implementei uma interface web em que a pessoa escolhe uma radiografia e recebe as probabilidades estimadas. A classificação roda no próprio navegador, o que reduz o custo de servidor. Como o arquivo do modelo tinha mais de 300 MB, ele foi convertido para um formato dividido em camadas, mais fácil de carregar pela web.')
      +'<figure>'+img('chest-xray-upload.png',1986,298,t('Screen to upload a radiograph','Tela de envio de uma radiografia'),'shot paper')+'</figure>'
      +'<figure>'+img('chest-xray-result.png',1976,504,t('Result screen with the radiograph and estimated probabilities','Tela de resultado com a radiografia e as probabilidades estimadas'),'shot paper')
      +f'<figcaption class="note">{t("The application shows COVID-19 with 100% probability, <strong>but this answer is wrong</strong>. The radiograph belongs to the collection by Cohen et al. [2], where it is recorded as pneumonia with no mention of COVID-19 (a case of interstitial pneumonia). A high probability does not guarantee a correct diagnosis.","A aplicação mostra COVID-19 com 100% de probabilidade, <strong>mas a resposta está errada</strong>. A radiografia pertence à coleção de Cohen et al. [2], em que está registrada como pneumonia, sem indicação de COVID-19 (um caso de pneumonia intersticial). Uma probabilidade alta não garante um diagnóstico correto.")} '
      +f'{t("Image","Imagem")}: <a href="https://www.eurorad.org/case/3834">Eurorad, {t("case","caso")} 3834</a>, {t("licence","licença")} <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>.</figcaption></figure>')
    cloud=sec(t('Cloud architecture','Arquitetura em nuvem'),
      p('I designed and deployed on AWS an architecture that separates training from serving. It was deployed only for the examining committee to evaluate.','Projetei e implantei na AWS uma arquitetura que separa o treinamento da disponibilização. A implantação foi feita apenas para a avaliação da banca.')
      +items('ul',[('<strong>S3</strong> stores the images, the trained model and the site files;','o <strong>S3</strong> guarda as imagens, o modelo treinado e os arquivos do site;'),
        ('<strong>AWS Batch</strong> runs preprocessing and training, on spot instances to cut cost;','o <strong>AWS Batch</strong> executa o pré-processamento e o treinamento, com instâncias spot para reduzir custo;'),
        ('<strong>CloudFront</strong> delivers the site and the model as static files;','o <strong>CloudFront</strong> distribui o site e o modelo como arquivos estáticos;'),
        ('<strong>Route 53</strong> gives the distribution its own address.','o <strong>Route 53</strong> associa um endereço próprio à distribuição.')])
      +'<figure>'+img('chest-xray-architecture.png',1016,572,t('Diagram of the deployed cloud architecture, with labels in Portuguese','Diagrama da arquitetura em nuvem implantada'),'shot paper')+'</figure>')
    results=sec(t('Results','Resultados'),
      table(t('Test set, 249 images','Conjunto de teste, 249 imagens'),[t('Metric','Métrica'),t('Value','Valor')],
        [[t('AUC (all classes together)','AUC (todas as classes em conjunto)'),n('0.84')],[t('Recall','Sensibilidade'),'86%'],[t('Precision','Precisão'),'24%'],[t('Categorical accuracy','Acurácia categórica'),'42%']])
      +p('Recall and precision were computed with a low decision threshold of 1/12 (about 8%). With it the model finds most findings but raises many false positives: roughly three out of four alerts are wrong. The AUC pools all classes, so it also reflects how often each one appears and says nothing about each disease.','Sensibilidade e precisão foram calculadas com um limiar de decisão baixo, de 1/12 (cerca de 8%). Com ele, o modelo encontra a maior parte dos achados, mas gera muitos falsos positivos: aproximadamente três em cada quatro alertas estão errados. O AUC reúne todas as classes, portanto também reflete a diferença de frequência entre elas e não indica o desempenho em cada doença.')
      +p('I do not show results per disease because that analysis used only 32 images, with some classes represented by a single case.','Não apresento resultados por doença porque essa análise foi feita com apenas 32 imagens, com algumas classes representadas por um único caso.')
      +p('How to read the metrics:','Como ler as métricas:')
      +items('ul',[('<strong>Recall:</strong> of the findings present, how many the model pointed out.','<strong>Sensibilidade:</strong> entre os achados presentes, quantos o modelo apontou.'),
        ('<strong>Precision:</strong> of the findings the model pointed out, how many were really there.','<strong>Precisão:</strong> entre os achados que o modelo apontou, quantos estavam de fato presentes.'),
        ('<strong>AUC:</strong> ability to rank positive cases above negative ones across all thresholds. It goes from 0.5 (chance) to 1.0.','<strong>AUC:</strong> capacidade de ordenar casos positivos acima dos negativos, considerando todos os limiares. Vai de 0,5 (acaso) a 1,0.'),
        ('<strong>Categorical accuracy:</strong> in how many images the most probable finding is the first one present in class order. It says little in a multi-label problem.','<strong>Acurácia categórica:</strong> em quantas imagens o achado mais provável coincide com o primeiro achado presente na ordem das classes. É pouco informativa em um problema multirrótulo.')])
      +p('With imbalanced data the ROC curve can look optimistic, and the precision and recall curve is usually more informative [16]. That is what happens here: the AUC looks good, but precision is low.','Em dados desbalanceados, a curva ROC pode passar uma impressão otimista, e a curva de precisão e sensibilidade costuma ser mais informativa [16]. É o que se vê aqui: o AUC parece bom, mas a precisão é baixa.'))
    limits=sec(t('Limits','Limitações'),
      p('This is an academic experiment and <strong>must not be used for diagnosis</strong>.','Este é um experimento acadêmico e <strong>não deve ser usado para diagnóstico</strong>.')
      +items('ul',[('<strong>No normal examples.</strong> Images without findings were left out of training, so the model did not learn to recognise a normal exam.','<strong>Sem exemplos normais.</strong> As imagens sem achados ficaram fora do treinamento, então o modelo não aprendeu a reconhecer um exame normal.'),
        ('<strong>Possible data leakage.</strong> The split was by image rather than by patient, with no fixed seed and reusing saved weights. Results may be optimistic.','<strong>Possível vazamento de dados.</strong> A divisão foi feita por imagem, e não por paciente, sem semente fixa e com reaproveitamento de pesos salvos. Os resultados podem estar otimistas.'),
        ('<strong>Image origin.</strong> COVID-19 cases come from a different dataset. The model may have learned traits of the source rather than of the disease, a problem already described in the literature [8, 9].','<strong>Origem das imagens.</strong> Os casos de COVID-19 vêm de uma base diferente. O modelo pode ter aprendido características da fonte, e não da doença, um problema já descrito na literatura [8, 9].'),
        ('<strong>Noisy labels.</strong> The automatic NIH labels contain errors [11].','<strong>Rótulos ruidosos.</strong> Os rótulos automáticos da base NIH têm erros [11].'),
        ('<strong>No clinical validation.</strong> The system was not tested in a real setting or compared with specialist reading.','<strong>Sem validação clínica.</strong> O sistema não foi testado em ambiente real nem comparado com a leitura de especialistas.'),
        ('<strong>Evaluation on altered images.</strong> The random training transforms were also applied to validation and test.','<strong>Avaliação com imagens alteradas.</strong> As transformações aleatórias do treinamento também foram aplicadas na validação e no teste.')]))
    nxt=sec(t('What I would do differently','O que eu faria diferente'),
      items('ol',[('Include radiographs without findings.','Incluir radiografias sem achados.'),
        ('Split training, validation and test by patient, with a fixed seed.','Separar treino, validação e teste por paciente, com semente fixa.'),
        ('Evaluate each disease on the full test set, without random transforms.','Avaliar cada doença no conjunto de teste completo, sem transformações aleatórias.'),
        ('Test the model on images from a source not used in training.','Testar o modelo com imagens de uma fonte não usada no treinamento.'),
        ('Compare the CNN with pretrained networks through transfer learning.','Comparar a CNN com redes pré-treinadas, por meio de transferência de aprendizado.'),
        ('Finish the explainability step. I started experiments with LIME [17] without reaching a result. Grad-CAM [18] would be another way to show the regions behind each answer.','Concluir a etapa de explicabilidade. Cheguei a iniciar testes com LIME [17], sem chegar a um resultado. Grad-CAM [18] seria outra opção para mostrar as regiões que influenciaram cada resposta.'),
        ('Report precision and recall curves, with confidence intervals.','Relatar curvas de precisão e sensibilidade, com intervalos de confiança.')]))
    learned=sec(t('What I learned','O que aprendi'),
      p('Building the system end to end showed that training a model is only part of the job. How the data is split, where the images come from and which metrics are chosen change what can be concluded from a result, especially in a health application.','Construir o sistema de ponta a ponta mostrou que treinar um modelo é só uma parte do trabalho. A forma de separar os dados, a origem das imagens e a escolha das métricas mudam o que se pode concluir de um resultado, principalmente em uma aplicação de saúde.')
      +'<p class="stack">Python, TensorFlow, Keras, scikit-learn, pandas, Jupyter, AWS</p>')
    refs=sec(t('References','Referências'),
      '<ol class="refs">'+''.join(f'<li>{a} <a href="{u}" hreflang="en">{title}</a>. {venue}.</li>' for a,title,venue,u in REFS)+'</ol>')
    return page(lang,'chest-xray.html',t('Chest radiograph classification with neural networks: Samuel Freitas','Classificação de radiografias de tórax com redes neurais: Samuel Freitas'),
      t('A master’s proof of concept: a CNN for 12 chest findings, a web application on AWS and the limits of its results.','Prova de conceito de mestrado: uma CNN para 12 achados no tórax, uma aplicação web na AWS e os limites dos resultados.'),
      '\n'.join([intro,summary,problem,related,data,model,app,cloud,results,limits,nxt,learned,refs]))

def case_coins(lang):
    t=lambda en,pt: en if lang=='en' else pt
    up='' if lang=='en' else '../'
    n=lambda v: v if lang=='en' else v.replace('.',',')
    def sec(h,inner): return f'<section class="section"><div class="container story"><h2>{h}</h2><div>{inner}</div></div></section>'
    def p(en,pt): return f'<p>{t(en,pt)}</p>'
    def items(tag,rows): return f'<{tag}>'+''.join(f'<li>{t(en,pt)}</li>' for en,pt in rows)+f'</{tag}>'
    def table(cap,head,rows):
        th=''.join(f'<th scope="col">{x}</th>' for x in head)
        tr=''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join(f'<td>{x}</td>' for x in r[1:])+'</tr>' for r in rows)
        return f'<div class="table-wrap" tabindex="0" role="region" aria-label="{cap}"><table><caption>{cap}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
    def fig(name,w,h,alt,cap,style=''):
        return f'<figure{style}><img loading="lazy" class="shot" src="{up}img/{name}" width="{w}" height="{h}" alt="{alt}"><figcaption class="note">{cap}</figcaption></figure>'

    intro=(f'<div class="container intro"><h1>{t("Counting the value of coins in a photo","Quanto dinheiro há em uma foto de moedas")}</h1>'
      f'<p class="lead">{t("A summary of my 2014 bachelor’s thesis in Information Systems at the Federal University of Ceará (Quixadá campus), supervised by Prof. Dr. Críston Pereira de Souza.","Um resumo da minha monografia de 2014 no Bacharelado em Sistemas de Informação da Universidade Federal do Ceará (campus Quixadá), com orientação do Prof. Dr. Críston Pereira de Souza.")}</p></div>')
    problem=sec(t('The problem','O problema'),
      p('Counting coins is slow by hand, especially for people with low vision, and counting machines are expensive and hard to carry. The goal was to take a photo with a phone or tablet, find the Brazilian coins in it and add up their value.',
        'Contar moedas à mão é demorado, principalmente para quem tem deficiência visual, e as máquinas de contagem são caras e pouco portáteis. O objetivo era tirar uma foto com um celular ou tablet, encontrar as moedas brasileiras nela e somar o valor.')
      +p('The work has two steps: find each coin in the image, then decide which coin it is. It was written in C++ with OpenCV.','O trabalho tem duas etapas: localizar cada moeda na imagem e depois decidir qual moeda ela é. A implementação foi feita em C++ com OpenCV.'))
    find=sec(t('Finding the coins','Encontrando as moedas'),
      p('The image is converted to grayscale and thresholded into black and white. Morphological operations (erosion and dilation) clean up the shapes, and the Hough circle transform looks for circles. Each circle becomes a mask that cuts one coin out of the original photo.',
        'A imagem é convertida para tons de cinza e binarizada em preto e branco. Operações morfológicas (erosão e dilatação) definem melhor os objetos, e a transformada de Hough procura círculos. Cada círculo vira uma máscara que recorta uma moeda da foto original.')
      +fig('coins-threshold.png',940,736,t('Black and white image with eight coins standing out from the background','Imagem em preto e branco com oito moedas destacadas do fundo'),
        t('The coins after thresholding and morphological operations.','As moedas depois da binarização e das operações morfológicas.')))
    data=sec(t('The data','Os dados'),
      p('I took the photos with an iPhone 3GS, an iPad 2 and an iPhone 5, at 3, 5 and 8 megapixels, with 5 to 20 coins of 5, 10, 25 and 50 centavos and 1 real. About 400 coin crops were collected for the classifiers.',
        'As fotos foram tiradas com um iPhone 3GS, um iPad 2 e um iPhone 5, em 3, 5 e 8 megapixels, com 5 a 20 moedas de 5, 10, 25 e 50 centavos e 1 real. Foram coletados cerca de 400 recortes de moedas para os classificadores.'))
    a=sec(t('Model A: points of interest','Modelo A: pontos de interesse'),
      p('The first idea was to recognise the design of each coin. SIFT finds points of interest, and their distances to the center, divided by the radius, go into a histogram of 20 bands. Because each band is a ring, turning the coin does not change the result.',
        'A primeira ideia foi reconhecer o desenho de cada moeda. O SIFT encontra pontos de interesse, e as distâncias deles até o centro, divididas pelo raio, formam um histograma de 20 faixas. Como cada faixa é um anel, girar a moeda não muda o resultado.')
      +fig('coins-rings.jpg',386,386,t('A coin divided into concentric rings with the points of interest marked','Moeda dividida em anéis concêntricos com os pontos de interesse marcados'),
        t('Points of interest and the rings used to build the histogram.','Pontos de interesse e os anéis usados para montar o histograma.'),' style="max-width:24rem"')
      +p('It did not work. The points were spread in much the same way on every coin, so the histograms barely differed. It also used more than 1 GB of memory in some cases.',
        'Não funcionou. Os pontos se distribuíam de forma muito parecida em todas as moedas, então os histogramas quase não se diferenciavam. Em alguns casos, ainda usava mais de 1 GB de memória.'))
    b=sec(t('Model B: size and color','Modelo B: tamanho e cor'),
      p('The second approach uses simpler features. A marker of known size, a 5 centavo coin painted red, is placed in the photo. It is used to correct the perspective and to turn a radius in pixels into an approximate real size. The classifier receives that radius, the average color and the average saturation.',
        'A segunda abordagem usa características mais simples. Um marcador de tamanho conhecido, uma moeda de 5 centavos pintada de vermelho, é colocado na foto. Ele serve para corrigir a perspectiva e converter o raio em pixels em um tamanho real aproximado. O classificador recebe esse raio, a cor média e a saturação média.')
      +fig('coins-colors.jpg',550,218,t('Both sides of the five Brazilian coins, with different colors','As duas faces das cinco moedas brasileiras, com cores diferentes'),
        t('Color and saturation help when two coins have similar sizes.','A cor e a saturação ajudam quando duas moedas têm tamanhos parecidos.')))
    results=sec(t('Results','Resultados'),
      p('I tested each model with a decision tree and with a neural network (multilayer perceptron).','Testei cada modelo com uma árvore de decisão e com uma rede neural (multilayer perceptron).')
      +table(t('Coins classified correctly','Moedas classificadas corretamente'),[t('Input','Entrada'),t('Decision tree','Árvore de decisão'),t('Neural network','Rede neural'),t('Crops','Recortes')],
        [[t('Model A: points of interest','Modelo A: pontos de interesse'),'34%','41%','366'],[t('Model B: size and color','Modelo B: tamanho e cor'),n('90.1%'),n('90.7%'),'364']])
      +p('With five coin values, a random guess would be right about 20% of the time. In Model B the radius alone reached 80%, and adding color and saturation took it to about 90%. With the tree, most mistakes involved 5 centavo coins, confused mainly with 10 and 25.',
        'Com cinco valores de moeda, um chute aleatório acertaria cerca de 20% das vezes. No Modelo B, só o raio chegou a 80%, e a inclusão da cor e da saturação levou a cerca de 90%. Com a árvore, a maior parte dos erros envolveu moedas de 5 centavos, confundidas principalmente com as de 10 e 25.')
      +p('These numbers apply to coins that had already been found. Finding them was the weaker step, and it depended heavily on resolution:','Esses números valem para moedas que já tinham sido encontradas. Encontrá-las foi a etapa mais fraca, e dependeu muito da resolução:')
      +table(t('Coins found in the photos','Moedas encontradas nas fotos'),[t('Resolution','Resolução'),t('Coins','Moedas'),t('Found','Encontradas'),t('Rate','Taxa')],
        [['3 MP','120','30','25%'],['5 MP','191','152',n('79.6%')],['8 MP','247','225',n('91.1%')],['Total','558','407',n('72.9%')]])
      +p('Low saturation, flash reflections and lens distortion near the edges made the algorithm miss coins.','Baixa saturação, reflexo do flash e a distorção da lente perto das bordas faziam o algoritmo ignorar moedas.')
      +fig('coins-detection.jpg',1386,518,t('Photo with many coins next to the same photo with a red circle around the coins found','Foto com várias moedas ao lado da mesma foto com um círculo vermelho nas moedas encontradas'),
        t('Original photo and coins found. Those near the left edge were missed.','Foto original e moedas encontradas. As próximas da borda esquerda ficaram de fora.')))
    phone=sec(t('On the phone','No celular'),
      p('I ported the code to iOS. Model B ran in 2 to 5 seconds per image. Model A could not run there, because the SIFT detector was missing from the OpenCV port used.',
        'Levei o código para o iOS. O Modelo B executou em 2 a 5 segundos por imagem. O Modelo A não pôde ser executado, porque o detector SIFT não existia no port do OpenCV utilizado.')
      +fig('coins-ios.jpg',479,850,t('iOS app showing an alert with a total of 60 centavos','Aplicativo iOS mostrando um alerta com o total de 60 centavos'),
        t('The iOS app showing the total.','O aplicativo iOS mostrando o total.'),' style="max-width:18rem"'))
    limits=sec(t('Limits and next steps','Limitações e próximos passos'),
      p('The algorithm for counting coins on a mobile device worked, but <strong>the goal of helping people with low vision was not met</strong>: on iOS the color range used to find the marker had to be adjusted by hand. Next steps would be a better way to recognise the marker and a detector that finds more coins without losing accuracy.',
        'O algoritmo de contagem funcionou em um dispositivo móvel, mas <strong>o objetivo de ajudar pessoas com deficiência visual não foi alcançado</strong>: no iOS, era preciso ajustar à mão a faixa de cor usada para encontrar o marcador. Os próximos passos seriam uma forma melhor de reconhecer o marcador e um detector que encontre mais moedas sem perder precisão.')
      +'<p class="stack">C++, OpenCV, iOS, SIFT</p>')
    return page(lang,'coin-counting.html',t('Counting the value of coins in images with computer vision: Samuel Freitas','Valor de moedas em imagens com visão computacional: Samuel Freitas'),
      t('A 2014 bachelor’s thesis: finding Brazilian coins in photos with OpenCV and classifying them by size and color.','Monografia de 2014: encontrar moedas brasileiras em fotos com OpenCV e classificá-las por tamanho e cor.'),
      '\n'.join([intro,problem,find,data,a,b,results,phone,limits]))

for lang,d in (('en',P),('pt',P+'/pt')):
    for name,fn in (('index.html',index),('geocoder.html',case),('parallel-sort.html',case_sort),('chest-xray.html',case_xray),('coin-counting.html',case_coins)):
        h=fn(lang).replace('</section><','</section>\n<').replace('</article><','</article>\n<')
        if lang=='pt' and name=='index.html': h=h.replace('href="geocoder.html">Ler','href="geocoder.html">Ler')
        open(f'{d}/{name}','w').write(h)
AI_TRAINING=['GPTBot','ClaudeBot','Google-Extended','Applebot-Extended','CCBot','meta-externalagent','Bytespider']
open(P+'/robots.txt','w').write('# Search engines are welcome. AI training crawlers are not.\n'
  +''.join(f'User-agent: {a}\n' for a in AI_TRAINING)+'Disallow: /\n\nUser-agent: *\nAllow: /\n\nSitemap: '+SITE+'sitemap.xml\n')
urls=''
for name in ('','geocoder.html','parallel-sort.html','chest-xray.html','coin-counting.html'):
    alt=''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{pre}{name}"/>' for h,pre in (('en',''),('pt-BR','pt/'),('x-default','')))
    urls+=''.join(f'<url><loc>{SITE}{pre}{name}</loc>{alt}</url>\n' for pre in ('','pt/'))
open(P+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+urls+'</urlset>\n')
open(P+'/README.md','w').write('''# Portfólio

Site estático (HTML e CSS), publicado com GitHub Pages em https://samuelfreitas.com.br.

- Inglês (padrão): `index.html`, `geocoder.html`, `parallel-sort.html`, `chest-xray.html` e `coin-counting.html`
- Português: os mesmos arquivos em `pt/`
- Currículos em PDF: `cv/`
- Busca: `sitemap.xml` e `robots.txt` (libera buscadores, pede que robôs de treinamento de IA não coletem)

## Editar

Os HTML, o `robots.txt`, o `sitemap.xml` e este README são gerados. Não edite esses arquivos à mão: mude `tools/build.py`, nos dois idiomas, e rode:

```bash
python3 tools/build.py
```

Os estilos (`*.css`) são editados direto.

Um `git push` na branch `main` atualiza o site.
''')
