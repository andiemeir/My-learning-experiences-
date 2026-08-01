const A = window.Astronomy;
const SIGNS = ['Carneiro','Touro','Gémeos','Caranguejo','Leão','Virgem','Balança','Escorpião','Sagitário','Capricórnio','Aquário','Peixes'];
const SIGN_GLYPHS = ['♈','♉','♊','♋','♌','♍','♎','♏','♐','♑','♒','♓'];
const HOUSE_TEXT = [
  'Identidade, corpo, iniciativa e forma de te apresentares.',
  'Recursos, dinheiro, segurança, valores e autoestima.',
  'Conversas, aprendizagem, deslocações e relações próximas.',
  'Casa, família, raízes, intimidade e base emocional.',
  'Criatividade, prazer, romance, filhos e expressão pessoal.',
  'Rotinas, trabalho diário, organização, saúde e cuidados.',
  'Relações, acordos, parcerias e confronto com o outro.',
  'Partilhas, intimidade, crises, perdas e transformação.',
  'Visão de mundo, estudos, viagens, fé e novos horizontes.',
  'Carreira, direção pública, ambição e reconhecimento.',
  'Amizades, redes, projetos coletivos e planos futuros.',
  'Recolhimento, descanso, inconsciente, encerramentos e cura.'
];
const PHASE_TEXT = {
  'Lua Nova':'Tempo simbólico de interiorização e começo. Favorece definir uma intenção antes de exigir resultados imediatos.',
  'Crescente':'O impulso está a ganhar forma. É uma fase de experimentar, ajustar e alimentar aquilo que queres ver crescer.',
  'Quarto Crescente':'Pode trazer tensão produtiva e necessidade de decisão. O avanço pede ação, mesmo que ainda existam dúvidas.',
  'Gibosa Crescente':'Fase de aperfeiçoamento. Observa o que já funciona, corrige excessos e prepara uma conclusão ou apresentação.',
  'Lua Cheia':'Tende a simbolizar revelação, culminação e maior intensidade emocional. Algo pode tornar-se mais visível ou consciente.',
  'Gibosa Minguante':'Tempo de compreender, partilhar e integrar o que aconteceu. A experiência começa a transformar-se em aprendizagem.',
  'Quarto Minguante':'Fase de revisão e libertação. Pode pedir limites, simplificação ou a decisão de não continuar da mesma forma.',
  'Minguante':'Favorece pausa, descanso, fecho e limpeza. Menos pressão para iniciar; mais espaço para escutar e concluir.'
};
const SIGN_TEXT = {
  'Carneiro':'As emoções procuram movimento, franqueza e iniciativa. A reação pode ser rápida; convém distinguir coragem de impulsividade.',
  'Touro':'A necessidade emocional centra-se em estabilidade, corpo, conforto e segurança. O ritmo lento pode ajudar a consolidar.',
  'Gémeos':'A Lua estimula curiosidade, conversa e circulação de ideias. Nomear o que sentes pode ser mais fácil do que permanecer em silêncio.',
  'Caranguejo':'A sensibilidade, a memória e a necessidade de proteção ficam acentuadas. Casa e vínculos próximos podem ganhar importância.',
  'Leão':'Há desejo de expressão, calor e reconhecimento. É um bom momento para perceber onde precisas de ser vista sem dramatizar.',
  'Virgem':'A atenção vai para detalhes, utilidade, organização e melhoria. Ajuda a pôr ordem, mas pode aumentar a autocrítica.',
  'Balança':'As emoções procuram equilíbrio e reciprocidade. Relações e decisões partilhadas ganham relevo, evitando agradar a qualquer preço.',
  'Escorpião':'A experiência tende a ser intensa, reservada e transformadora. Assuntos de confiança, controlo ou intimidade podem emergir.',
  'Sagitário':'Surge necessidade de espaço, significado e perspetiva. Aprender, viajar ou mudar de enquadramento pode aliviar a pressão.',
  'Capricórnio':'As emoções pedem estrutura, responsabilidade e resultados. A competência ajuda, mas não deve substituir o cuidado emocional.',
  'Aquário':'Há maior necessidade de liberdade, distância e visão coletiva. Amizades, ideias novas e padrões pouco convencionais destacam-se.',
  'Peixes':'A sensibilidade e a imaginação aumentam. Intuição e compaixão podem crescer, juntamente com a necessidade de limites claros.'
};
const BODY_TEXT = {
  'Sol':'identidade, confiança e direção pessoal','Lua':'necessidades emocionais e hábitos','Mercúrio':'pensamento, conversas e decisões',
  'Vénus':'afetos, relações, prazer e valores','Marte':'ação, desejo, irritação e coragem','Júpiter':'expansão, confiança e oportunidades',
  'Saturno':'responsabilidade, limites e maturidade','Urano':'mudança, liberdade e imprevisto','Neptuno':'sensibilidade, idealização e confusão',
  'Plutão':'poder, intensidade e transformação','Nodo verdadeiro':'direção de crescimento e experiências significativas','Quíron':'vulnerabilidade, aprendizagem e reparação',
  'Ascendente':'presença, corpo e iniciativa','Meio do Céu':'carreira, exposição e direção pública','Parte da Fortuna':'facilidade, realização e sensação de alinhamento',
  'Lilith':'autonomia, desejo instintivo e temas recusados','Lilith (1)':'instinto, sombra e independência','Ceres':'cuidado, nutrição e separação','Pallas':'estratégia, padrões e inteligência criativa','Juno':'compromisso, reciprocidade e parceria','Vesta':'dedicação, foco e espaço interior'
};
const ASPECT_TEXT = {
  'conjunção':'concentra e intensifica o tema','sextil':'abre uma possibilidade que precisa de participação','quadratura':'cria fricção e pede um ajustamento consciente','trígono':'facilita a expressão, embora possa passar despercebido','oposição':'torna visível uma polaridade entre duas necessidades'
};
const TOPIC_HOUSES = {'Carreira':[2,6,10],'Negócios':[2,6,7,8,10,11],'Amizades':[3,7,11],'Amor':[5,7,8],'Família':[4],'Saúde e bem-estar':[1,6,12]};
const TRANSIT_PLANETS = [
  {name:'Marte',glyph:'♂',body:A.Body.Mars,orb:2.5,maxDays:45,text:'mobiliza ação, coragem, desejo e também possíveis conflitos'},
  {name:'Júpiter',glyph:'♃',body:A.Body.Jupiter,orb:3,maxDays:150,text:'amplia experiências, confiança, oportunidades e excessos'},
  {name:'Saturno',glyph:'♄',body:A.Body.Saturn,orb:3,maxDays:240,text:'pede estrutura, responsabilidade, limites e maturidade'},
  {name:'Urano',glyph:'♅',body:A.Body.Uranus,orb:3,maxDays:420,text:'introduz mudança, libertação, instabilidade e novas possibilidades'},
  {name:'Neptuno',glyph:'♆',body:A.Body.Neptune,orb:3,maxDays:500,text:'aumenta sensibilidade e imaginação, mas pode desfazer certezas'},
  {name:'Plutão',glyph:'♇',body:A.Body.Pluto,orb:3,maxDays:600,text:'intensifica processos de poder, verdade, perda e transformação profunda'}
];
const ASPECTS = [{a:0,n:'conjunção',s:'☌'},{a:60,n:'sextil',s:'⚹'},{a:90,n:'quadratura',s:'□'},{a:120,n:'trígono',s:'△'},{a:180,n:'oposição',s:'☍'}];
const STORE = 'lua-mudancas-diario-v3';
const PEOPLE_STORE = 'lua-mudancas-pessoas-v3';
const PROFILE_STORE = 'lua-mudancas-perfil-v3';
let entries = readEntries();
let customPeople = readPeople();
let profile = readProfile();
let calendarDate = new Date(new Date().getFullYear(),new Date().getMonth(),1,12);

function readEntries(){try{return JSON.parse(localStorage.getItem(STORE)||'[]')}catch{return []}}
function saveEntries(){localStorage.setItem(STORE,JSON.stringify(entries));}
function readPeople(){try{return JSON.parse(localStorage.getItem(PEOPLE_STORE)||'[]')}catch{return []}}
function savePeople(){localStorage.setItem(PEOPLE_STORE,JSON.stringify(customPeople));}
function readProfile(){try{return JSON.parse(localStorage.getItem(PROFILE_STORE)||'null')}catch{return null}}
function saveProfile(){localStorage.setItem(PROFILE_STORE,JSON.stringify(profile));}
function allPeople(){return [...(profile?[profile]:[]),...customPeople]}
function currentNatal(){return profile?.chart||[]}
function dateAtNoon(value){return new Date(`${value}T12:00:00`)}
function isoDate(d){return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`}
function norm(x){return ((x%360)+360)%360}
function angleDistance(a,b){let d=Math.abs(norm(a)-norm(b));return Math.min(d,360-d)}
function moonLongitude(date){return norm(A.Ecliptic(A.GeoVector(A.Body.Moon,date,true)).elon)}
function planetLongitude(body,date){return norm(A.Ecliptic(A.GeoVector(body,date,true)).elon)}
function phaseInfo(angle){
  const phases=[['Lua Nova','●'],['Crescente','◔'],['Quarto Crescente','◐'],['Gibosa Crescente','◕'],['Lua Cheia','○'],['Gibosa Minguante','◕'],['Quarto Minguante','◑'],['Minguante','◒']];
  return phases[Math.floor((norm(angle)+22.5)/45)%8];
}
function astroFor(value){
  const date=dateAtNoon(value), phase=A.MoonPhase(date), lon=moonLongitude(date), sign=Math.floor(lon/30), degree=lon%30;
  const illumination=(1-Math.cos(phase*Math.PI/180))/2*100;
  const contacts=[];
  currentNatal().forEach(([name,glyph,pos])=>ASPECTS.forEach(aspect=>{const orb=Math.abs(angleDistance(lon,pos)-aspect.a);if(orb<=3)contacts.push({name,glyph,aspect:aspect.n,symbol:aspect.s,orb})}));
  contacts.sort((a,b)=>a.orb-b.orb);
  const p=phaseInfo(phase);
  return {date,phase,phaseName:p[0],phaseGlyph:p[1],lon,sign,signName:SIGNS[sign],signGlyph:SIGN_GLYPHS[sign],degree,illumination,house:null,contacts};
}
function formatDate(d,opts={day:'numeric',month:'long',year:'numeric'}){return new Intl.DateTimeFormat('pt-PT',opts).format(d)}
function moonSummary(a){return `${a.phaseGlyph} ${a.phaseName} · Lua em ${a.signName} ${a.degree.toFixed(1)}°`}
function topicGuidance(a,topic){
  if(topic==='Geral')return `A fase ${a.phaseName.toLowerCase()} indica o tipo de movimento; ${a.signName} descreve o tom emocional com que o vives. Compara esta leitura com os contactos ao teu mapa natal e com o que registares no diário.`;
  const phaseAction=a.phase<180?'desenvolver, experimentar e observar o que está a crescer':'compreender resultados, ajustar e libertar o que perdeu utilidade';
  return `Em ${topic.toLowerCase()}, a fase sugere ${phaseAction}, prestando atenção ao modo emocional de ${a.signName}. Observa coincidências e padrões sem os tratar como causalidade.`;
}
function aspectExplanation(c){return `Este contacto ${ASPECT_TEXT[c.aspect]} no campo de ${BODY_TEXT[c.name]||'experiência pessoal'}. Como é lunar, tende a ser breve: observa reações e acontecimentos, evitando tratá-lo isoladamente como uma previsão.`}
function signedMotion(body,date){const next=new Date(date);next.setDate(next.getDate()+1);let d=planetLongitude(body,next)-planetLongitude(body,date);if(d>180)d-=360;if(d<-180)d+=360;return d}
function transitDistance(body,date,natalPos,aspect){return Math.abs(angleDistance(planetLongitude(body,date),natalPos)-aspect)}
function transitWindow(t,natalPos,aspect,date){
  const walk=direction=>{let d=new Date(date),last=new Date(date);for(let i=0;i<t.maxDays;i++){d=new Date(d);d.setDate(d.getDate()+direction);if(transitDistance(t.body,d,natalPos,aspect)>t.orb)return last;last=d}return last};
  return [walk(-1),walk(1)];
}
function mediumContacts(date){
  const found=[];
  TRANSIT_PLANETS.forEach(t=>{
    const lon=planetLongitude(t.body,date),retro=signedMotion(t.body,date)<0;
    currentNatal().forEach(([name,glyph,pos])=>ASPECTS.forEach(aspect=>{const orb=Math.abs(angleDistance(lon,pos)-aspect.a);if(orb<=t.orb){const window=transitWindow(t,pos,aspect.a,date);found.push({...t,natalName:name,natalGlyph:glyph,aspect:aspect.n,aspectSymbol:aspect.s,orb,retro,start:window[0],end:window[1]})}}));
  });
  return found.sort((a,b)=>a.orb-b.orb).slice(0,10);
}
function transitExplanation(t){
  const mode=t.retro?'Em movimento retrógrado, tende a trazer revisão, repetição ou interiorização.':'Em movimento direto, tende a desenvolver o processo de forma mais exterior e progressiva.';
  return `${t.name} ${ASPECT_TEXT[t.aspect]} em ${BODY_TEXT[t.natalName]||'experiência pessoal'}; ${t.text}. ${mode}`;
}
function renderMediumTransits(a){
  const contacts=mediumContacts(a.date),host=document.querySelector('#mediumTransits');
  if(!contacts.length){host.innerHTML='<p class="empty">Não há contactos maiores dentro dos orbes definidos nesta data. Isto não significa ausência de acontecimentos; apenas que não existe um trânsito médio exato aos pontos principais do mapa.</p>';return}
  host.innerHTML=contacts.map(t=>`<article class="medium-row"><div class="planet-badge">${t.glyph}</div><div><div class="medium-title"><strong>${t.name} ${t.aspect} ${t.natalGlyph} ${t.natalName}</strong><span>${t.retro?'retrógrado':'direto'} · orbe ${t.orb.toFixed(1)}°</span></div><p>${transitExplanation(t)}</p><small>Janela aproximada: ${formatDate(t.start,{day:'numeric',month:'short',year:'numeric'})} — ${formatDate(t.end,{day:'numeric',month:'short',year:'numeric'})}</small></div></article>`).join('');
}

const PERSON_PLANETS = [
  ['Sol','☉',A.Body.Sun],['Lua','☽',A.Body.Moon],['Mercúrio','☿',A.Body.Mercury],['Vénus','♀',A.Body.Venus],['Marte','♂',A.Body.Mars],
  ['Júpiter','♃',A.Body.Jupiter],['Saturno','♄',A.Body.Saturn],['Urano','♅',A.Body.Uranus],['Neptuno','♆',A.Body.Neptune],['Plutão','♇',A.Body.Pluto]
];
function chartForBirth(date,time,offset){
  const utcLike=new Date(`${date}T${time||'12:00'}:00Z`),moment=new Date(utcLike.getTime()-Number(offset||0)*3600000);
  return PERSON_PLANETS.map(([name,glyph,body])=>[name,glyph,planetLongitude(body,moment)]);
}
function signOfPosition(pos){return SIGNS[Math.floor(norm(pos)/30)]}
function initials(name){return name.split(/\s+/).slice(0,2).map(x=>x[0]).join('').toUpperCase()}
function renderPeople(){
  const host=document.querySelector('#peopleList');
  if(!allPeople().length){host.innerHTML='<div class="card empty">Cria primeiro o teu perfil principal em “Os meus dados”.</div>';return}
  host.innerHTML=allPeople().map(p=>`<article class="person-card"><div class="person-avatar">${initials(p.name)}</div><div class="person-main"><span class="tag">${escapeHtml(p.relation)}</span><h3>${escapeHtml(p.name)}</h3><p>${formatDate(dateAtNoon(p.birthDate))} · ${p.birthTime||'hora desconhecida'} · ${escapeHtml(p.city)}, ${escapeHtml(p.country)}</p><div class="person-big-three"><b>☉ ${p.sun||signOfPosition(p.chart[0][2])}</b><b>☽ ${p.moon||signOfPosition(p.chart[1][2])}</b><b>AC por calcular</b></div><small>Hora: ${escapeHtml(p.confidence)}</small></div>${p.locked?'':`<button class="person-delete" data-person-delete="${p.id}" title="Apagar pessoa">×</button>`}</article>`).join('');
  host.querySelectorAll('[data-person-delete]').forEach(b=>b.onclick=()=>{if(confirm('Apagar esta pessoa e os respetivos dados?')){customPeople=customPeople.filter(p=>p.id!==b.dataset.personDelete);savePeople();renderPeople();renderPersonSelectors();toast('Pessoa apagada')}});
}
function renderPersonSelectors(){
  const a=document.querySelector('#personA'),b=document.querySelector('#personB'),oldA=a.value||'profile',oldB=b.value||customPeople[0]?.id||'profile';
  const options=allPeople().map(p=>`<option value="${p.id}">${escapeHtml(p.name)}</option>`).join('');a.innerHTML=options;b.innerHTML=options;
  a.value=allPeople().some(p=>p.id===oldA)?oldA:(allPeople()[0]?.id||'');b.value=allPeople().some(p=>p.id===oldB)?oldB:(allPeople()[1]?.id||allPeople()[0]?.id||'');
  if(a.value===b.value&&allPeople().length>1)b.value=allPeople().find(p=>p.id!==a.value).id;
  renderCompatibility();
}
function compatibilityOrb(a,b){
  const lum=['Sol','Lua'],personal=['Mercúrio','Vénus','Marte'],angles=['Ascendente','Meio do Céu'];
  const special=['Parte da Fortuna','Lilith','Lilith (1)','Ceres','Pallas','Juno','Vesta'];if(special.includes(a)||special.includes(b))return 2;
  if(lum.includes(a)&&lum.includes(b))return 7;if(lum.includes(a)||lum.includes(b))return 6;if(personal.includes(a)||personal.includes(b))return 5;if(angles.includes(a)||angles.includes(b))return 4;return 3;
}
function compatibilityCategory(a,b){
  const names=[a,b];if(names.includes('Lua')||names.includes('Ceres'))return 'Emoções';if(names.includes('Mercúrio')||names.includes('Pallas'))return 'Comunicação';if(names.includes('Vénus')||names.includes('Marte')||names.includes('Lilith')||names.includes('Lilith (1)'))return 'Atração e afeto';if(names.includes('Saturno')||names.includes('Ascendente')||names.includes('Meio do Céu')||names.includes('Juno')||names.includes('Vesta'))return 'Compromisso e estrutura';if(names.includes('Júpiter')||names.includes('Nodo verdadeiro')||names.includes('Quíron')||names.includes('Parte da Fortuna'))return 'Crescimento';return 'Dinâmica geral';
}
function synastryAspects(p1,p2){
  const outer=['Urano','Neptuno','Plutão'],result=[];
  const chart1=[...p1.chart,...(p1.extras||[]).filter(x=>x.type!=='star').map(x=>[x.name,x.glyph,x.pos])],chart2=[...p2.chart,...(p2.extras||[]).filter(x=>x.type!=='star').map(x=>[x.name,x.glyph,x.pos])];
  chart1.forEach(([n1,g1,pos1])=>chart2.forEach(([n2,g2,pos2])=>{if(outer.includes(n1)&&outer.includes(n2))return;ASPECTS.forEach(aspect=>{const orb=Math.abs(angleDistance(pos1,pos2)-aspect.a),limit=compatibilityOrb(n1,n2);if(orb<=limit)result.push({n1,g1,n2,g2,aspect:aspect.n,symbol:aspect.s,orb,category:compatibilityCategory(n1,n2)})})}));
  return result.sort((a,b)=>a.orb-b.orb);
}
const PAIR_MEANINGS = {
  'Juno|Lua':'Há facilidade em reconhecer necessidades emocionais dentro do vínculo e em imaginar compromisso como algo acolhedor, não apenas formal.',
  'Ceres|Saturno':'O cuidado encontra a responsabilidade. Pode criar lealdade prática, mas também momentos em que apoio e obrigação parecem confundidos.',
  'Marte|Mercúrio':'As conversas ganham rapidez, coragem e poder de decisão. O mesmo dinamismo pode transformar desacordo em debate aceso.',
  'Mercúrio|Saturno':'Existe capacidade para conversas sérias, planeamento e decisões duradouras. É importante evitar que prudência soe a crítica ou censura.',
  'Mercúrio|Quíron':'As palavras podem tocar zonas muito sensíveis. Com delicadeza, a comunicação ajuda a compreender feridas antigas; sem cuidado, pode reabri-las.',
  'Mercúrio|Mercúrio':'Os dois organizam ideias de maneira diferente. Isto amplia perspetivas, mas exige confirmar o que cada um realmente quis dizer.',
  'Mercúrio|Neptuno':'Há comunicação intuitiva e imaginação partilhada, juntamente com risco de suposições, mensagens vagas ou ouvir aquilo que se deseja ouvir.',
  'Lilith|Marte':'A atração tende a ser instintiva e provocadora. Autonomia, desejo e limites precisam de ser falados sem jogos de poder.',
  'Sol|Vénus':'Um tende a apreciar naturalmente a forma de ser do outro. Favorece carinho, admiração, prazer em estar juntos e vontade de agradar.',
  'Plutão|Vénus':'O afeto ganha magnetismo e profundidade. Pode transformar valores e desejos, mas pede atenção a ciúme, controlo ou medo de perder.',
  'Marte|Plutão':'Há grande força conjunta, intensidade física e capacidade para atravessar crises. A energia precisa de objetivos comuns para não virar disputa.',
  'Meio do Céu|Urano':'A relação pode alterar planos, carreira ou direção pública de forma inesperada. Liberdade e estabilidade profissional precisam de coexistir.',
  'Quíron|Saturno':'Responsabilidade e vulnerabilidade encontram-se. Pode haver apoio consistente, mas também medo de julgamento ou sensação de não ser suficiente.',
  'Ascendente|Neptuno':'Existe forte sensibilidade à presença do outro, com fascínio e projeção. Ver a pessoa real, além da imagem ideal, é essencial.',
  'Ascendente|Nodo verdadeiro':'O encontro pode parecer significativo e estimular uma nova direção pessoal. O sentido cresce através das escolhas reais, não apenas da sensação de destino.',
  'Júpiter|Neptuno':'Sonhos, fé e imaginação podem expandir-se em conjunto. É inspirador quando existem bases concretas e confuso quando tudo fica na promessa.',
  'Nodo verdadeiro|Quíron':'A relação pode ativar aprendizagens através de vulnerabilidades antigas. Crescimento não exige salvar o outro, mas criar espaço para responsabilidade pessoal.',
  'Júpiter|Urano':'Estimula aventura, mudança e liberdade. Pode trazer oportunidades inesperadas, com tendência para assumir riscos maiores do que o previsto.',
  'Júpiter|Plutão':'Há potencial para crescimento profundo, ambição e recuperação depois de crises. Convém alinhar ética, poder e objetivos.',
  'Sol|Urano':'A relação desperta individualidade e necessidade de liberdade. Mantém-se viva com novidade, mas ressente-se de controlo ou imprevisibilidade excessiva.',
  'Plutão|Sol':'Um toca profundamente a identidade do outro. Pode favorecer transformação e coragem, desde que influência não se torne pressão ou domínio.',
  'Sol|Sol':'As identidades têm uma forma própria de cooperação. O vínculo beneficia quando ambos reconhecem objetivos e ritmos diferentes sem competir por direção.'
};
const ASPECT_NUANCE = {
  'conjunção':'O contacto é concentrado e difícil de ignorar; os dois temas funcionam quase como uma só força.',
  'sextil':'Existe uma oportunidade utilizável, mas ela cresce através de iniciativa e escolhas conscientes.',
  'trígono':'A dinâmica tende a fluir naturalmente; o cuidado é não a tomar como garantida.',
  'quadratura':'A diferença gera química e fricção. Obriga a criar uma terceira maneira de funcionar, em vez de decidir quem tem razão.',
  'oposição':'Cada pessoa pode representar um polo da questão. A complementaridade aparece quando deixam de projetar no outro aquilo que precisam de integrar.'
};
function pairKey(a,b){return [a,b].sort((x,y)=>x.localeCompare(y,'pt')).join('|')}
function dedupeAspects(aspects){const seen=new Set();return aspects.filter(x=>{const key=`${pairKey(x.n1,x.n2)}|${x.aspect}`;if(seen.has(key))return false;seen.add(key);return true})}
function compatibilityMeaning(x,p1,p2){
  const base=PAIR_MEANINGS[pairKey(x.n1,x.n2)]||`Este contacto liga ${BODY_TEXT[x.n1]||x.n1} de ${p1.name.split(' ')[0]} a ${BODY_TEXT[x.n2]||x.n2} de ${p2.name.split(' ')[0]}.`;
  const experience=`${p1.name.split(' ')[0]} tende a expressar o lado de ${x.n1}; ${p2.name.split(' ')[0]} recebe e responde através de ${x.n2}.`;
  return `${base} ${ASPECT_NUANCE[x.aspect]} ${experience}`;
}
function hasPair(aspects,a,b,aspect){return aspects.some(x=>pairKey(x.n1,x.n2)===pairKey(a,b)&&(!aspect||x.aspect===aspect))}
function relationshipNarrative(aspects,p1,p2){
  const parts=[];
  if(hasPair(aspects,'Sol','Vénus')&&(hasPair(aspects,'Plutão','Vénus')||hasPair(aspects,'Lilith','Marte')))parts.push('Existe uma combinação clara de afeto e magnetismo: a admiração é espontânea, mas a intensidade pode tornar temas de desejo, ciúme ou autonomia difíceis de ignorar.');
  if(hasPair(aspects,'Mercúrio','Marte')&&hasPair(aspects,'Mercúrio','Saturno')&&hasPair(aspects,'Mercúrio','Mercúrio','quadratura'))parts.push('A comunicação tem recursos fortes para agir e resolver problemas, mas os estilos mentais não são iguais. Podem construir muito quando desaceleram o debate e confirmam significados antes de reagir.');
  if(hasPair(aspects,'Juno','Lua')&&hasPair(aspects,'Ceres','Saturno'))parts.push('Há capacidade para compromisso emocional e cuidado consistente. O ponto delicado é evitar que cuidar se transforme em obrigação, cobrança ou distribuição desigual de responsabilidades.');
  if(hasPair(aspects,'Sol','Urano')||hasPair(aspects,'Ascendente','Neptuno'))parts.push('A relação precisa simultaneamente de liberdade e clareza. Novidade aproxima; idealização ou imprevisibilidade excessiva podem afastar.');
  if(!parts.length)parts.push(`A ligação entre ${p1.name.split(' ')[0]} e ${p2.name.split(' ')[0]} combina aspetos fluidos e exigentes. Os contactos mais exatos mostram onde a relação tende a ser sentida com maior intensidade.`);
  return parts;
}
function renderCompatibility(){
  const p1=allPeople().find(p=>p.id===document.querySelector('#personA').value),p2=allPeople().find(p=>p.id===document.querySelector('#personB').value),summary=document.querySelector('#compatibilitySummary'),host=document.querySelector('#compatibilityDimensions');
  if(!p1||!p2||p1.id===p2.id){summary.innerHTML='<div class="card empty">Escolhe duas pessoas diferentes.</div>';host.innerHTML='';return}
  const aspects=dedupeAspects(synastryAspects(p1,p2)),flowing=aspects.filter(x=>['sextil','trígono'].includes(x.aspect)),challenging=aspects.filter(x=>['quadratura','oposição'].includes(x.aspect)),exact=aspects.filter(x=>x.orb<=1).length,narrative=relationshipNarrative(aspects,p1,p2);
  const brief=x=>`${x.symbol} ${x.g1} ${x.n1}–${x.g2} ${x.n2} (${x.orb.toFixed(1)}°)`;
  summary.innerHTML=`<article class="compat-hero"><div class="compat-person"><span>${initials(p1.name)}</span><strong>${escapeHtml(p1.name)}</strong><small>☉ ${p1.sun||signOfPosition(p1.chart[0][2])} · ☽ ${p1.moon||signOfPosition(p1.chart[1][2])}</small></div><div class="compat-center"><b>${exact}</b><span>contactos principais &lt; 1°</span><p>${flowing.length} fluidos · ${challenging.length} exigentes</p></div><div class="compat-person"><span>${initials(p2.name)}</span><strong>${escapeHtml(p2.name)}</strong><small>☉ ${p2.sun||signOfPosition(p2.chart[0][2])} · ☽ ${p2.moon||signOfPosition(p2.chart[1][2])}</small></div></article><article class="relationship-reading"><p class="eyebrow">LEITURA INTEGRADA</p><h3>A assinatura desta relação</h3>${narrative.map(x=>`<p>${x}</p>`).join('')}<div class="reading-columns"><div><h4>Recursos mais fortes</h4><ul>${flowing.slice(0,3).map(x=>`<li>${brief(x)}</li>`).join('')}</ul></div><div><h4>Zonas a cuidar</h4><ul>${challenging.slice(0,3).map(x=>`<li>${brief(x)}</li>`).join('')}</ul></div></div></article>`;
  const order=['Emoções','Comunicação','Atração e afeto','Compromisso e estrutura','Crescimento','Dinâmica geral'];
  host.innerHTML=order.map(category=>{const items=aspects.filter(x=>x.category===category).slice(0,3);if(!items.length)return'';return `<article class="compat-card"><p class="eyebrow">${category}</p>${items.map(x=>`<div class="compat-aspect"><div><strong>${x.symbol} ${x.g1} ${x.n1} — ${x.g2} ${x.n2}</strong><span>orbe ${x.orb.toFixed(1)}°</span></div><p>${compatibilityMeaning(x,p1,p2)}</p></div>`).join('')}</article>`}).join('');
}

function updateConsult(value){
  const a=astroFor(value);
  document.querySelector('#displayDate').textContent=formatDate(a.date,{weekday:'long',day:'numeric',month:'long',year:'numeric'});
  document.querySelector('#phaseName').textContent=a.phaseName;
  document.querySelector('#moonGlyph').textContent=a.phaseGlyph;
  document.querySelector('#moonPosition').textContent=`Lua em ${a.signGlyph} ${a.signName} · ${a.degree.toFixed(1)}°`;
  document.querySelector('#illuminationBar').style.width=`${a.illumination}%`;
  document.querySelector('#illuminationText').textContent=`${a.illumination.toFixed(0)}% iluminada`;
  document.querySelector('#houseTitle').textContent=profile?'Mapa natal ativo':'Perfil necessário';
  document.querySelector('#houseText').textContent=profile?'Os contactos lunares abaixo são calculados sobre os teus planetas natais. Casas e Ascendente não são apresentados sem coordenadas geográficas verificadas.':'Cria o teu perfil para calcular contactos ao mapa natal e trânsitos personalizados.';
  document.querySelector('#phaseReadingTitle').textContent=a.phaseName;
  document.querySelector('#phaseReadingText').textContent=PHASE_TEXT[a.phaseName];
  document.querySelector('#signReadingTitle').textContent=`Lua em ${a.signName}`;
  document.querySelector('#signReadingText').textContent=SIGN_TEXT[a.signName];
  const topic=document.querySelector('#readingTopic').value;
  document.querySelector('#topicReadingTitle').textContent=topic==='Geral'?'Tema do dia':topic;
  document.querySelector('#topicReadingText').textContent=topicGuidance(a,topic);
  const strongest=a.contacts[0];
  document.querySelector('#reflectionPrompt').textContent=strongest?`Que reação relacionada com ${BODY_TEXT[strongest.name]||strongest.name} está a pedir atenção hoje?`:'Que emoção, decisão ou mudança gostarias de observar e registar hoje?';
  renderMediumTransits(a);
  const list=document.querySelector('#aspectsList');
  list.innerHTML=a.contacts.length?a.contacts.map(c=>`<div class="aspect-row"><span class="aspect-symbol">${c.symbol}</span><div><strong>Lua ${c.aspect} ${c.glyph} ${c.name}</strong><small>${aspectExplanation(c)}</small></div><span class="aspect-orb">${c.orb.toFixed(1)}°</span></div>`).join(''):'<p class="empty">Sem aspetos maiores dentro de 3° neste momento. Observa a fase e o signo lunar sem necessidade de procurar um acontecimento específico.</p>';
  calendarDate=new Date(a.date.getFullYear(),a.date.getMonth(),1,12);renderCalendar();
}

function renderCalendar(){
  const year=calendarDate.getFullYear(),month=calendarDate.getMonth();
  document.querySelector('#monthTitle').textContent=formatDate(calendarDate,{month:'long',year:'numeric'});
  const first=(new Date(year,month,1).getDay()+6)%7,days=new Date(year,month+1,0).getDate();
  const selected=document.querySelector('#selectedDate').value, grid=document.querySelector('#calendarGrid');
  let html='';for(let i=0;i<first;i++)html+='<span class="day other"></span>';
  for(let day=1;day<=days;day++){
    const d=new Date(year,month,day,12),iso=isoDate(d),a=astroFor(iso),has=entries.some(e=>e.date===iso);
    html+=`<button class="day ${iso===selected?'selected':''}" data-date="${iso}"><b>${day}</b><span title="${a.phaseName}, ${a.signName}">${a.signGlyph}</span>${has?'<i class="event-dot"></i>':''}</button>`;
  }
  grid.innerHTML=html;grid.querySelectorAll('[data-date]').forEach(b=>b.onclick=()=>{document.querySelector('#selectedDate').value=b.dataset.date;updateConsult(b.dataset.date)});
}

function switchTab(id){document.querySelectorAll('.tab,.tab-panel').forEach(x=>x.classList.remove('active'));document.querySelector(`.tab[data-tab="${id}"]`).classList.add('active');document.querySelector(`#${id}`).classList.add('active');if(id==='diario')renderEntries();if(id==='padroes')renderPatterns();if(id==='pessoas')renderPeople();if(id==='compatibilidades')renderPersonSelectors()}
function openEntry(date,id=''){
  const f=document.querySelector('#entryForm');f.reset();document.querySelector('#entryId').value=id;document.querySelector('#dialogTitle').textContent=id?'Editar registo':'Registar uma mudança';
  if(id){const e=entries.find(x=>x.id===id);['Date','Category','Title','Intensity','Mood','Notes'].forEach(k=>document.querySelector(`#entry${k}`).value=e[k.toLowerCase()])}else document.querySelector('#entryDate').value=date;
  updateEntryPreview();document.querySelector('#entryDialog').showModal();
}
function updateEntryPreview(){const value=document.querySelector('#entryDate').value;if(value)document.querySelector('#entryMoonPreview').textContent=moonSummary(astroFor(value))}
function toast(text){const t=document.createElement('div');t.className='toast';t.textContent=text;document.body.appendChild(t);setTimeout(()=>t.remove(),2600)}

function renderEntries(){
  const q=document.querySelector('#searchEntries').value.toLowerCase(),cat=document.querySelector('#filterCategory').value;
  const filtered=[...entries].sort((a,b)=>b.date.localeCompare(a.date)).filter(e=>(!cat||e.category===cat)&&(!q||`${e.title} ${e.notes} ${e.category}`.toLowerCase().includes(q)));
  const host=document.querySelector('#entriesList');
  if(!filtered.length){host.innerHTML='<div class="card empty">Ainda não há registos com estes critérios. Começa por anotar uma mudança, decisão, encontro ou alteração de energia.</div>';return}
  host.innerHTML=filtered.map(e=>{const d=dateAtNoon(e.date),a=e.astro||astroFor(e.date);return `<article class="entry"><div class="entry-date"><strong>${d.getDate()}</strong><span>${formatDate(d,{month:'short',year:'numeric'})}</span></div><div><h3>${escapeHtml(e.title)}</h3><p><span class="tag">${escapeHtml(e.category)}</span>${moonSummary(a)} · impacto ${e.intensity}/5</p>${e.notes?`<p style="margin-top:8px">${escapeHtml(e.notes)}</p>`:''}</div><div class="entry-actions"><button data-edit="${e.id}" title="Editar">✎</button><button data-delete="${e.id}" title="Apagar">×</button></div></article>`}).join('');
  host.querySelectorAll('[data-edit]').forEach(b=>b.onclick=()=>openEntry('',b.dataset.edit));
  host.querySelectorAll('[data-delete]').forEach(b=>b.onclick=()=>{if(confirm('Apagar este registo?')){entries=entries.filter(e=>e.id!==b.dataset.delete);saveEntries();renderEntries();renderCalendar();toast('Registo apagado')}});
}
function escapeHtml(s=''){return s.replace(/[&<>'"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'}[c]))}
function countsBy(items,key){return items.reduce((o,x)=>{const k=key(x);o[k]=(o[k]||0)+1;return o},{})}
function topOf(counts){return Object.entries(counts).sort((a,b)=>b[1]-a[1])[0]||['—',0]}
function bars(counts){const vals=Object.entries(counts).sort((a,b)=>b[1]-a[1]).slice(0,6),max=Math.max(1,...vals.map(x=>x[1]));return `<div class="bars">${vals.map(([k,v])=>`<div class="bar-row"><div class="bar-label"><span>${k}</span><b>${v}</b></div><div class="bar-track"><span style="width:${v/max*100}%"></span></div></div>`).join('')}</div>`}
function renderPatterns(){
  const host=document.querySelector('#patternsContent');if(!entries.length){host.innerHTML='<div class="card empty">Os padrões aparecerão depois de adicionares registos. Com 8 a 12 acontecimentos já será possível começar a comparar fases, signos e temas.</div>';return}
  const phase=countsBy(entries,e=>(e.astro||astroFor(e.date)).phaseName),sign=countsBy(entries,e=>(e.astro||astroFor(e.date)).signName),category=countsBy(entries,e=>e.category),topPhase=topOf(phase),topSign=topOf(sign);
  host.innerHTML=`<div class="patterns-grid"><article class="pattern-card"><p class="eyebrow">REGISTOS</p><strong>${entries.length}</strong><p>Acontecimentos e mudanças guardados.</p>${bars(category)}</article><article class="pattern-card"><p class="eyebrow">FASE MAIS PRESENTE</p><strong>${topPhase[0]}</strong><p>${topPhase[1]} registo(s) nesta fase lunar.</p>${bars(phase)}</article><article class="pattern-card"><p class="eyebrow">SIGNO LUNAR MAIS PRESENTE</p><strong>${topSign[0]}</strong><p>${topSign[1]} registo(s) com a Lua neste signo.</p>${bars(sign)}</article></div><p class="footnote">Estes resultados descrevem apenas a distribuição dos registos existentes. Ganham contexto com o tempo e não demonstram causalidade.</p>`;
}

function renderProfileUI(){
  const name=document.querySelector('#profileName'),birth=document.querySelector('#profileBirth'),big=document.querySelector('#profileBigThree'),details=document.querySelector('#profileDetails');
  if(!profile){name.textContent='Cria o teu perfil';birth.textContent='Os teus dados ficam neste navegador';big.innerHTML='<b>☉ —</b><b>☽ —</b><b>AC —</b>';details.innerHTML='<p>Cria o teu perfil para personalizar luas, trânsitos e compatibilidades.</p>';return}
  name.textContent=profile.name;birth.textContent=`${formatDate(dateAtNoon(profile.birthDate))} · ${profile.birthTime||'hora desconhecida'} · ${profile.city}`;
  big.innerHTML=`<b>☉ ${profile.sun}</b><b>☽ ${profile.moon}</b><b>AC por calcular</b>`;
  details.innerHTML=`<dl><dt>Nome</dt><dd>${escapeHtml(profile.name)}</dd><dt>Data</dt><dd>${formatDate(dateAtNoon(profile.birthDate))}</dd><dt>Hora</dt><dd>${profile.birthTime||'desconhecida'} — ${escapeHtml(profile.confidence)}</dd><dt>Local</dt><dd>${escapeHtml(profile.city)}, ${escapeHtml(profile.country)}</dd></dl>`;
}
function openProfileDialog(){
  const f=document.querySelector('#profileForm');f.reset();document.querySelector('#profileInputUtcOffset').value=profile?.utcOffset??0;
  if(profile){document.querySelector('#profileInputName').value=profile.name;document.querySelector('#profileInputBirthDate').value=profile.birthDate;document.querySelector('#profileInputBirthTime').value=profile.birthTime||'';document.querySelector('#profileInputCity').value=profile.city;document.querySelector('#profileInputCountry').value=profile.country;document.querySelector('#profileInputConfidence').value=profile.confidence}
  document.querySelector('#profileDialog').showModal();
}

document.querySelectorAll('.tab').forEach(b=>b.onclick=()=>switchTab(b.dataset.tab));
document.querySelector('#editProfileBtn').onclick=openProfileDialog;
document.querySelector('#profileCard').onclick=()=>{if(!profile)openProfileDialog()};
['#closeProfileDialog','#cancelProfileDialog'].forEach(id=>document.querySelector(id).onclick=()=>document.querySelector('#profileDialog').close());
document.querySelector('#profileForm').onsubmit=e=>{
  e.preventDefault();const birthDate=document.querySelector('#profileInputBirthDate').value,birthTime=document.querySelector('#profileInputBirthTime').value,offset=Number(document.querySelector('#profileInputUtcOffset').value||0),chart=chartForBirth(birthDate,birthTime,offset);
  profile={id:'profile',name:document.querySelector('#profileInputName').value.trim(),relation:'Eu',birthDate,birthTime,city:document.querySelector('#profileInputCity').value.trim(),country:document.querySelector('#profileInputCountry').value.trim(),confidence:document.querySelector('#profileInputConfidence').value,utcOffset:offset,sun:signOfPosition(chart[0][2]),moon:signOfPosition(chart[1][2]),asc:null,chart,locked:true};
  saveProfile();document.querySelector('#profileDialog').close();renderProfileUI();renderPeople();renderPersonSelectors();updateConsult(document.querySelector('#selectedDate').value);toast('Perfil guardado neste navegador');
};
document.querySelector('#newPersonBtn').onclick=()=>{document.querySelector('#personForm').reset();document.querySelector('#personUtcOffset').value='0';document.querySelector('#personDialog').showModal()};
['#closePersonDialog','#cancelPersonDialog'].forEach(id=>document.querySelector(id).onclick=()=>document.querySelector('#personDialog').close());
document.querySelector('#personForm').onsubmit=e=>{
  e.preventDefault();const birthDate=document.querySelector('#personBirthDate').value,birthTime=document.querySelector('#personBirthTime').value,offset=document.querySelector('#personUtcOffset').value,chart=chartForBirth(birthDate,birthTime,offset);
  customPeople.push({id:`person-${crypto.randomUUID()}`,name:document.querySelector('#personName').value.trim(),relation:document.querySelector('#personRelation').value,birthDate,birthTime,city:document.querySelector('#personCity').value.trim(),country:document.querySelector('#personCountry').value.trim(),confidence:document.querySelector('#personTimeConfidence').value,utcOffset:Number(offset),notes:document.querySelector('#personNotes').value.trim(),sun:signOfPosition(chart[0][2]),moon:signOfPosition(chart[1][2]),asc:null,chart});
  savePeople();document.querySelector('#personDialog').close();renderPeople();renderPersonSelectors();toast('Pessoa adicionada à biblioteca');
};
document.querySelector('#personA').onchange=renderCompatibility;document.querySelector('#personB').onchange=renderCompatibility;
document.querySelector('#selectedDate').onchange=e=>updateConsult(e.target.value);
document.querySelector('#readingTopic').onchange=()=>updateConsult(document.querySelector('#selectedDate').value);
document.querySelector('#todayBtn').onclick=()=>{const value=isoDate(new Date());document.querySelector('#selectedDate').value=value;updateConsult(value)};
document.querySelector('#registerFromDate').onclick=()=>openEntry(document.querySelector('#selectedDate').value);
document.querySelector('#newEntryBtn').onclick=()=>openEntry(document.querySelector('#selectedDate').value);
document.querySelector('#prevMonth').onclick=()=>{calendarDate.setMonth(calendarDate.getMonth()-1);renderCalendar()};
document.querySelector('#nextMonth').onclick=()=>{calendarDate.setMonth(calendarDate.getMonth()+1);renderCalendar()};
document.querySelector('#entryDate').onchange=updateEntryPreview;
['#closeDialog','#cancelDialog'].forEach(id=>document.querySelector(id).onclick=()=>document.querySelector('#entryDialog').close());
document.querySelector('#entryForm').onsubmit=e=>{
  e.preventDefault();const id=document.querySelector('#entryId').value||crypto.randomUUID(),date=document.querySelector('#entryDate').value;
  const item={id,date,category:document.querySelector('#entryCategory').value,title:document.querySelector('#entryTitle').value.trim(),intensity:document.querySelector('#entryIntensity').value,mood:document.querySelector('#entryMood').value,notes:document.querySelector('#entryNotes').value.trim(),astro:astroFor(date)};
  const index=entries.findIndex(x=>x.id===id);if(index>=0)entries[index]=item;else entries.push(item);saveEntries();document.querySelector('#entryDialog').close();renderCalendar();switchTab('diario');toast('Registo guardado neste computador');
};
document.querySelector('#searchEntries').oninput=renderEntries;document.querySelector('#filterCategory').onchange=renderEntries;
document.querySelector('#exportBtn').onclick=()=>{const blob=new Blob([JSON.stringify({app:'Lua & Mudanças',version:3,exported:new Date().toISOString(),profile,entries,customPeople},null,2)],{type:'application/json'}),a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=`lua-mudancas-backup-${isoDate(new Date())}.json`;a.click();URL.revokeObjectURL(a.href);toast('Cópia de segurança criada')};
document.querySelector('#importInput').onchange=async e=>{try{const data=JSON.parse(await e.target.files[0].text());if(!Array.isArray(data.entries))throw Error();if(confirm(`Importar ${data.entries.length} registo(s) e os perfis guardados? Isto substitui os dados atuais.`)){profile=data.profile||null;entries=data.entries;customPeople=Array.isArray(data.customPeople)?data.customPeople:[];saveProfile();saveEntries();savePeople();renderProfileUI();renderCalendar();renderPeople();renderPersonSelectors();updateConsult(document.querySelector('#selectedDate').value);toast('Dados importados')}}catch{alert('Não foi possível ler esta cópia de segurança.')}e.target.value=''};
const initialDate=isoDate(new Date());document.querySelector('#selectedDate').value=initialDate;document.querySelector('#consultYear').textContent=`CONSULTA PESSOAL · ${new Date().getFullYear()}`;
renderProfileUI();renderPeople();renderPersonSelectors();updateConsult(initialDate);
if(!profile)setTimeout(openProfileDialog,250);
