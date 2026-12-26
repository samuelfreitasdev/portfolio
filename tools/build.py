"""Gera as páginas do site, o robots.txt e o sitemap.xml. Uso: python3 tools/build.py"""
import json
import pathlib
import re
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

def page(lang,name,title,desc,body,extra_js=''):
    t=lambda en,pt: en if lang=='en' else pt
    up='' if lang=='en' else '../'
    home='index.html'
    pre='' if name=='index.html' else home
    url=lambda l: SITE+('' if l=='en' else 'pt/')+('' if name=='index.html' else name)
    other=('pt/'+name) if lang=='en' else ('../'+name)
    olabel,olang,oname=('PT','pt-BR','Ver em português') if lang=='en' else ('EN','en','Read in English')
    nav=(f'<a href="{pre}#{t("projects","projetos")}">{t("Projects","Projetos")}</a>'
         f'<a href="{pre}#{t("experience","experiencia")}">{t("Experience","Experiência")}</a>'
         f'<a href="{pre}#{t("about","sobre")}">{t("About","Sobre")}</a>'
         f'<a href="{GH}">GitHub</a>'
         f'<a href="{other}" lang="{olang}" hreflang="{olang}" aria-label="{olabel}: {oname}">{olabel}</a>'
         f'<button type="button" class="theme">{t("Light theme","Tema claro")}</button>')
    theme=('<script>{const r=document.documentElement,b=document.querySelector(".theme"),m=matchMedia("(prefers-color-scheme: light)"),sys=()=>m.matches?"light":"dark",p=()=>b.textContent=r.dataset.theme==="light"?'
      f'"{t("Dark theme","Tema escuro")}":"{t("Light theme","Tema claro")}";p();b.addEventListener("click",()=>{{r.dataset.theme=r.dataset.theme==="light"?"dark":"light";try{{r.dataset.theme===sys()?localStorage.removeItem("tema"):localStorage.setItem("tema",r.dataset.theme)}}catch(e){{}};p()}});m.addEventListener("change",()=>{{let c;try{{c=localStorage.getItem("tema")}}catch(e){{}}if(!c){{r.dataset.theme=sys();p()}}}})}}</script>')
    return (f'<!doctype html>\n<html lang="{t("en","pt-BR")}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
      f'<title>{title}</title>\n<meta name="description" content="{desc}">\n<link rel="canonical" href="{url(lang)}">\n'
      f'<link rel="alternate" hreflang="en" href="{url("en")}">\n<link rel="alternate" hreflang="pt-BR" href="{url("pt")}">\n<link rel="alternate" hreflang="x-default" href="{url("en")}">\n'
      f'<meta property="og:type" content="website">\n<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{url(lang)}">\n<meta property="og:image" content="{SITE}img/geocoder.png">\n'
      f'{person(lang) if name=="index.html" else ""}{HEADJS}\n{FONTS}\n<link rel="stylesheet" href="{up}styles.css">\n</head>\n<body>\n<a class="skip" href="#top">{t("Skip to content","Pular para o conteúdo")}</a>\n'
      f'<header class="container"><div class="nav"><a class="wordmark" href="{pre or "#top"}">Samuel Freitas</a><nav class="links" aria-label="{t("Main","Principal")}">{nav}</nav></div></header>\n'
      f'<main id="top">\n{body}\n</main>\n<footer class="footer"><div class="container"><span>Samuel Freitas</span><a class="text-link" href="{GH}">GitHub</a></div></footer>\n{extra_js}{theme}\n</body>\n</html>\n')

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
      f'<a class="text-link" href="parallel-sort.html">{t("Read the case study","Ler o estudo de caso")}</a><br><a class="text-link" href="https://samuelfreitasdev.github.io/so-parallel-sort/">{t("Try the demo","Ver a demonstração")}</a><br><a class="text-link" href="{GH}/so-parallel-sort">{t("Code on GitHub","Código no GitHub")}</a></div></article>')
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
      (uni,t("Chest radiograph classification with convolutional neural networks.","Classificação de radiografias de tórax com redes neurais convolucionais."),t('2019 to 2022','2019 a 2022'),t("Master's in Computer Science","Mestrado em Ciência da Computação")),
      (uni,t("Thesis in computer vision with OpenCV: counting the value of coins in images, with neural networks and decision trees (over 90% accuracy with the trees).","Monografia em visão computacional com OpenCV: valor total de moedas em imagens, com redes neurais e árvores de decisão (mais de 90% de acerto com as árvores)."),t('2010 to 2014','2010 a 2014'),t("Bachelor's in Information Systems","Bacharelado em Sistemas de Informação"))])
    exp=(f'<section class="section" id="{t("experience","experiencia")}"><div class="container"><div class="head"><h2>{t("Experience","Experiência")}</h2><div><p class="lead">{t("Over 15 years, from apps to production infrastructure.","Mais de 15 anos, do aplicativo à infraestrutura em produção.")}</p></div></div><dl class="skills">{dl}</dl>'
      f'<p class="certs">{t("Oracle Certified Professional Java Programmer 6 and Web Component Developer 5. Portuguese (native), English (advanced).","Oracle Certified Professional Java Programmer 6 e Web Component Developer 5. Português nativo, inglês avançado.")}</p>{prof}{acad}</div></section>')
    def c(label,href,text): return f'<li><small>{label}</small><a class="text-link" href="{href}">{text}</a></li>'
    about=(f'<section class="section" id="{t("about","sobre")}"><div class="container about"><div><h2>{t("About me","Sobre mim")}</h2>'
      f'<p class="lead">{t("I live in Quixadá, Brazil (UTC-3), and work remotely with a team spread across five countries.","Moro em Quixadá, no Ceará (UTC-3), e trabalho remoto com um time espalhado por cinco países.")}</p>'
      f'<p>{t("On hard problems I reproduce the scenario in a local lab, measure each component and write an RFC so the team can decide together.","Em problemas difíceis, reproduzo o cenário em um laboratório local, meço cada componente e escrevo uma RFC para o time decidir junto.")}</p>'
      f'<p class="actions">{cvlinks}</p></div><ul class="contact">'
      +c('E-mail','mailto:fresamuel@gmail.com','fresamuel@gmail.com')+c('LinkedIn','https://www.linkedin.com/in/fresamuel','linkedin.com/in/fresamuel')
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
    concepts=sec(t('Operating system concepts','Conceitos de sistemas operacionais'),
      f'<p>{t("Threads and shared memory, a race condition and the lock that prevents it, join, a thread pool with work stealing and the limits described by Amdahl. The demo shows the reading with and without the lock, and each concept links to the lines of code that apply it.","Threads e memória compartilhada, uma condição de corrida e o lock que a evita, join, um pool de threads com roubo de tarefas e os limites descritos por Amdahl. A demonstração mostra a leitura com e sem lock, e cada conceito aponta para as linhas do código que o aplicam.")}</p>')
    arch=sec(t('How it is built','Como foi construído'),
      f'<p>{t("Kotlin on the JDK fork/join framework, with no web framework: the demo uses the HTTP server of the JDK and a single HTML page, published as a static site that replays recorded runs. Unit, integration and concept tests run on every pull request, and Docker and a Makefile run it locally.","Kotlin sobre o fork/join do JDK, sem framework web: a demonstração usa o servidor HTTP do JDK e uma única página HTML, publicada como site estático que reproduz execuções gravadas. Testes unitários, de integração e de conceitos rodam em cada pull request, e Docker com um Makefile executam tudo localmente.")}</p><p class="stack">Kotlin, ForkJoinPool, JUnit, Docker, GitHub Actions</p>')
    limits=sec(t('Limits','Limites'),f'<p>{t("The timings come from one machine and random numbers, so they compare versions and are not a general benchmark. The demo pauses the threads on purpose so they can be followed, and forces the bad order when the lock is off.","Os tempos vêm de uma máquina e de números aleatórios, então comparam versões e não são um benchmark geral. A demonstração pausa as threads de propósito para dar para acompanhar, e força a ordem ruim quando o lock está desligado.")}</p>')
    more=sec(t('Read more','Leia mais'),
      f'<ul class="contact"><li><small>{t("Demo","Demonstração")}</small><a class="text-link" href="{demo}">so-parallel-sort</a></li>'
      f'<li><small>{t("Concepts and references","Conceitos e referências")}</small><a class="text-link" href="{repo}/blob/master/docs/os-concepts{t("",".pt-BR")}.md">{t("Operating system concepts","Conceitos de sistemas operacionais")}</a></li>'
      f'<li><small>GitHub</small><a class="text-link" href="{repo}">so-parallel-sort</a></li></ul>')
    return page(lang,'parallel-sort.html',t('Parallel merge sort case study in Kotlin: Samuel Freitas','Estudo de caso de merge sort paralelo em Kotlin: Samuel Freitas'),
      t('A parallel sort that got slower with more threads, measured and fixed.','Uma ordenação paralela que ficava mais lenta com mais threads, medida e corrigida.'),
      '\n'.join([intro,problem,fixes,results,concepts,arch,limits,more]))

for lang,d in (('en',P),('pt',P+'/pt')):
    for name,fn in (('index.html',index),('geocoder.html',case),('parallel-sort.html',case_sort)):
        h=fn(lang).replace('</section><','</section>\n<').replace('</article><','</article>\n<')
        if lang=='pt' and name=='index.html': h=h.replace('href="geocoder.html">Ler','href="geocoder.html">Ler')
        open(f'{d}/{name}','w').write(h)
AI_TRAINING=['GPTBot','ClaudeBot','Google-Extended','Applebot-Extended','CCBot','meta-externalagent','Bytespider']
open(P+'/robots.txt','w').write('# Search engines are welcome. AI training crawlers are not.\n'
  +''.join(f'User-agent: {a}\n' for a in AI_TRAINING)+'Disallow: /\n\nUser-agent: *\nAllow: /\n\nSitemap: '+SITE+'sitemap.xml\n')
urls=''
for name in ('','geocoder.html','parallel-sort.html'):
    alt=''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{pre}{name}"/>' for h,pre in (('en',''),('pt-BR','pt/'),('x-default','')))
    urls+=''.join(f'<url><loc>{SITE}{pre}{name}</loc>{alt}</url>\n' for pre in ('','pt/'))
open(P+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+urls+'</urlset>\n')
open(P+'/README.md','w').write('''# Portfólio

Site estático (HTML e CSS), publicado com GitHub Pages em https://samuelfreitas.com.br.

- Inglês (padrão): `index.html`, `geocoder.html` e `parallel-sort.html`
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
