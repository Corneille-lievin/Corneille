from flask import Flask,request,jsonify
import requests,os
app=Flask(__name__)
CLE=os.environ.get("GROQ_API_KEY","")
if not CLE and __name__=="__main__":
 CLE=input("Colle ta cle Groq : ")
HTML=r"""
<!DOCTYPE html><html lang="fr"><head>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Corneille</title><link rel="manifest" href="/manifest.json"><meta name="theme-color" content="#111111"><link rel="apple-touch-icon" href="/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Roboto:wght@400;500;700&family=Poppins:wght@400;500;600&family=Montserrat:wght@400;500;600&family=Open+Sans:wght@400;600&family=Lato:wght@400;700&family=Nunito:wght@400;600;700&family=Quicksand:wght@400;500;600&family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,600&family=Merriweather:wght@400;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<style>
:root{--bg:#212121;--side:#171717;--tx:#ececec;--mu:#b4b4b4;--box:#2f2f2f;--hv:#2a2a2a;--bd:#424242}
body.light{--bg:#fff;--side:#f9f9f9;--tx:#0d0d0d;--mu:#5d5d5d;--box:#f4f4f4;--hv:#ececec;--bd:#e5e5e5}
*{box-sizing:border-box;font-family:var(--font,'Inter',sans-serif);-webkit-font-smoothing:antialiased}
body{margin:0;height:100dvh;background:var(--bg);color:var(--tx);overflow:hidden;display:flex;transition:.2s}
#start{position:fixed;inset:0;z-index:100;background:#000;display:none;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:28px;text-align:center;overflow-y:auto}
#start.open{display:flex}
#start .logo{font-size:44px}
#start h1{font-family:'Playfair Display',serif;font-style:italic;font-size:40px;line-height:1.35;margin:0;background:linear-gradient(90deg,#38bdf8,#60a5fa,#818cf8,#22d3ee);-webkit-background-clip:text;background-clip:text;color:transparent}
#start p{color:#93c5fd;font-size:15px;margin:0}
.field{width:100%;max-width:340px;background:#0a1628;border:1px solid #1d4ed8;color:#dbeafe;border-radius:16px;padding:15px;font-size:16px;outline:none;text-align:center}
.field::placeholder{color:#5b7fa6}
#gmailBtn{width:100%;max-width:340px;background:#fff;color:#111;border-radius:16px;padding:15px;font-size:16px;font-weight:600}
#addrRow{display:flex;gap:10px;width:100%;max-width:340px}
.addr{flex:1;background:#0a1628;border:1px solid #1d4ed8;color:#93c5fd;border-radius:16px;padding:13px;font-size:16px;font-weight:600}
.addr.active{background:#1d4ed8;color:#fff}
.choice{width:100%;max-width:340px;background:#0a1628;border:1px solid #1d4ed8;color:#dbeafe;border-radius:20px;padding:16px;font-size:17px;font-weight:600;text-align:left}
.choice small{display:block;color:#93c5fd;font-weight:normal;font-size:13px;margin-top:5px;line-height:1.5}
.choice:active{background:#12294d}
.panel{position:fixed;inset:0;z-index:90;background:rgba(0,0,0,.6);display:none;align-items:center;justify-content:center;padding:20px}
.panel.open{display:flex}
.card{background:var(--side);border:1px solid var(--bd);border-radius:22px;padding:22px;width:100%;max-width:420px;display:flex;flex-direction:column;gap:14px;max-height:90dvh;overflow-y:auto}
.card h2{margin:0;font-size:22px}
.card p{margin:0;color:var(--mu);line-height:1.55;font-size:14px}
.card textarea,.card input{background:var(--box);border:none;outline:none;color:var(--tx);border-radius:14px;padding:14px;font-size:16px;width:100%}
.card textarea{min-height:120px;resize:vertical;line-height:1.6}
.bigBtn{background:var(--tx);color:var(--bg);border-radius:14px;padding:14px;font-size:16px;font-weight:600;width:100%}
.ghostBtn{background:var(--box);color:var(--tx);border-radius:14px;padding:14px;font-size:16px;width:100%}
#secResult,#habitsText{line-height:1.7;font-size:15px;white-space:pre-wrap}
#overlay{position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:15;display:none}
#overlay.open{display:block}
#side{position:fixed;left:-270px;top:0;width:260px;height:100dvh;z-index:20;transition:.25s;background:var(--side);padding:12px;display:flex;flex-direction:column;gap:8px}
#side.open{left:0;box-shadow:5px 0 20px rgba(0,0,0,.4)}
button{cursor:pointer;border:none;background:none;color:var(--tx)}
.sideBtn{width:100%;text-align:left;padding:11px;border-radius:10px;font-size:15px}
.sideBtn:hover{background:var(--hv)}
#search{background:var(--box);border:none;outline:none;color:var(--tx);padding:11px 14px;border-radius:12px;font-size:15px;width:100%}
#hist{overflow-y:auto;flex:1}
.row{display:flex;align-items:center}.row .chat{flex:1;min-width:0}
.chat{text-align:left;padding:10px;border-radius:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.chat.active{background:var(--hv)}.del,.ren{padding:7px 5px;opacity:.6;flex-shrink:0}
#main{flex:1;display:flex;flex-direction:column;min-width:0}
#top{padding:12px 16px;display:flex;align-items:center;gap:6px}
#menu{font-size:22px;margin-right:8px}
#modelBtn{font-size:24px;font-weight:600;padding:6px 8px;border-radius:10px}
#modelBtn span{color:var(--mu);font-weight:normal}.sp{flex:1}
.icon{width:40px;height:40px;border-radius:50%;font-size:17px;font-weight:600}
.icon:hover{background:var(--hv)}
.menu{position:fixed;top:58px;z-index:30;background:var(--side);border:1px solid var(--bd);border-radius:16px;padding:8px;width:240px;display:none;box-shadow:0 10px 30px rgba(0,0,0,.35);max-height:70dvh;overflow-y:auto}
.menu.open{display:block}
#fonts{right:12px}#models{left:52px}
.menu button{display:block;width:100%;text-align:left;padding:11px 12px;border-radius:10px;font-size:15px}
.menu button:hover,.menu button.active{background:var(--hv)}
.menu small{display:block;color:var(--mu);font-size:12px;margin-top:2px}
#msgs{flex:1;overflow-y:auto;padding:20px}
#wel{text-align:center;margin-top:12vh}
#wel h1{font-size:30px;font-weight:600;letter-spacing:-.6px}
.sugg{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:25px}
.sugg button{border:1px solid var(--bd);padding:12px 16px;border-radius:22px}
.msg{max-width:720px;margin:18px auto;line-height:1.75;font-size:16px}
.user{text-align:right;white-space:pre-wrap}
.user span{background:var(--box);padding:10px 16px;border-radius:22px;display:inline-block;text-align:left}
.md p{margin:8px 0}
.md h1,.md h2,.md h3{margin:18px 0 8px;line-height:1.3}
.md ul,.md ol{padding-left:24px;margin:8px 0}
.md li{margin:4px 0}
.md code{font-family:'JetBrains Mono',monospace;background:var(--box);padding:2px 6px;border-radius:6px;font-size:14px}
.md pre{background:#0d0d0d;color:#ececec;padding:16px;border-radius:14px;overflow-x:auto;margin:12px 0}
.md pre code{background:none;padding:0;color:#ececec}
.md table{border-collapse:collapse;margin:12px 0;display:block;overflow-x:auto}
.md th,.md td{border:1px solid var(--bd);padding:8px 12px;text-align:left}
.md blockquote{border-left:3px solid var(--bd);margin:12px 0;padding-left:14px;color:var(--mu)}
.md a{color:#60a5fa}
.actions{display:flex;gap:4px;margin-top:6px}
.act{font-size:13px;color:var(--mu);padding:4px 8px;border-radius:8px}
.act:hover{background:var(--hv)}
#form{max-width:760px;width:100%;margin:auto;padding:12px}
#preview{display:none;max-width:120px;border-radius:14px;margin-bottom:8px}
#fileName{display:none;background:var(--box);border-radius:12px;padding:8px 12px;margin-bottom:8px;font-size:14px}
#box{display:flex;align-items:center;gap:2px;background:var(--box);border-radius:28px;padding:6px 6px 6px 8px}
.tool{width:38px;height:38px;border-radius:50%;font-size:18px;flex-shrink:0}
.tool:hover{background:var(--hv)}
#input{flex:1;background:none;border:none;outline:none;color:var(--tx);font-size:16px;min-width:0;padding-left:8px}
#send{width:38px;height:38px;border-radius:50%;background:var(--tx);color:var(--bg);font-size:18px;flex-shrink:0}
#note{text-align:center;color:var(--mu);font-size:12px;padding:6px}
#voice{position:fixed;inset:0;z-index:50;background:var(--bg);display:none;flex-direction:column;align-items:center;justify-content:center;gap:20px;padding:24px;text-align:center}
#voice.open{display:flex}
#closeV{position:absolute;top:18px;right:18px;width:44px;height:44px;border-radius:50%;background:var(--box);font-size:18px}
#orb{width:300px;height:300px}
#vSt{font-size:20px;font-weight:600}
#vTx{color:var(--mu);line-height:1.6;max-width:520px;max-height:22dvh;overflow-y:auto}
</style></head><body>
<div id="start">
<div class="logo">🐦‍⬛</div>
<h1>Bienvenue dans Corneille,<br>votre assistant personnel</h1>
<p>Comment puis-je t'appeler ?</p>
<input id="nameInput" class="field" placeholder="Ton prénom (optionnel)" autocomplete="off">
<input id="emailInput" class="field" type="email" placeholder="Ton adresse mail (optionnel)" autocomplete="off">
<button id="gmailBtn">📧 Continuer avec Gmail</button>
<p>Tu préfères que je te dise...</p>
<div id="addrRow">
<button class="addr" data-a="tu">Tu</button>
<button class="addr" data-a="vous">Vous</button>
</div>
<p>Et comment veux-tu que je te parle ?</p>
<button class="choice" data-p="professeur">👨‍🏫 Professeur<small>Je t'explique tout pas à pas, avec des exemples et des exercices.</small></button>
<button class="choice" data-p="ami">😊 Ami<small>Je te parle simplement et chaleureusement, comme un copain.</small></button>
</div>
<div id="memoryPanel" class="panel"><div class="card">
<h2>🧠 Mémoire des habitudes</h2>
<p>Corneille apprend toute seule de tes questions : tes sujets préférés, tes heures, tes langues. Tout reste sur ton téléphone.</p>
<div id="habitsText"></div>
<button class="ghostBtn" id="clearHabits">🗑 Effacer ma mémoire</button>
<button class="bigBtn" id="closeNotes">Fermer</button>
</div></div>
<div id="securityPanel" class="panel"><div class="card">
<h2>🛡️ Sécurité</h2>
<p>Colle un lien ou un message suspect reçu par SMS, WhatsApp ou mail. Corneille va l'analyser et te dire si ça ressemble à une arnaque.</p>
<textarea id="secInput" placeholder="Colle le lien ou le message suspect ici..."></textarea>
<button class="bigBtn" id="analyzeBtn">🔍 Analyser</button>
<p>Ou teste la force d'un mot de passe. Il reste sur ton téléphone, il n'est envoyé nulle part.</p>
<input id="pwdInput" type="password" placeholder="Mot de passe à tester">
<button class="ghostBtn" id="pwdBtn">🔐 Tester ce mot de passe</button>
<div id="secResult"></div>
<button class="ghostBtn" id="closeSec">Fermer</button>
</div></div>
<div id="overlay"></div>
<div id="side"><button class="sideBtn" id="new">✎ Nouveau chat</button>
<input id="search" placeholder="🔍 Rechercher un chat">
<div id="hist"></div>
<button class="sideBtn" id="memoryBtn">🧠 Mémoire</button>
<button class="sideBtn" id="securityBtn">🛡️ Sécurité</button>
<button class="sideBtn" id="mailBtn">📧 Envoyer ce chat par mail</button>
<button class="sideBtn" id="exportBtn">💾 Sauvegarder mes chats</button>
<button class="sideBtn" id="importBtn">📥 Restaurer une sauvegarde</button>
<input type="file" id="importFile" accept=".json" hidden>
<button class="sideBtn" id="personaBtn">🎭 Prénom, mail et personnalité</button></div>
<div id="main">
<div id="top"><button id="menu">☰</button>
<button id="modelBtn">Corneille <span>›</span></button><div class="sp"></div>
<button class="icon" id="fontBtn">Aa</button>
<button class="icon" id="themeBtn">☀️</button></div>
<div id="fonts" class="menu"></div>
<div id="models" class="menu"></div>
<div id="msgs"></div>
<form id="form"><img id="preview"><div id="fileName"></div><div id="box">
<button type="button" class="tool" id="attachBtn">📎</button>
<input type="file" id="file" accept="image/*,.txt,.py,.js,.html,.css,.json,.md,.csv" hidden>
<input id="input" placeholder="Posez une question" autocomplete="off">
<button type="button" class="tool" id="micBtn">🎤</button>
<button type="button" class="tool" id="voiceBtn">🎙️</button>
<button id="send">↑</button></div>
<div id="note">Corneille peut faire des erreurs. Vérifiez les informations importantes.</div></form></div>
<div id="voice"><button id="closeV">✕</button>
<canvas id="orb" width="600" height="600"></canvas>
<div id="vSt">Je t'écoute...</div><div id="vTx">Parle, l'anneau va bouger avec ta voix</div></div>
<script>
const $=id=>document.getElementById(id);
let persona=localStorage.getItem("persona")||"";
let userName=localStorage.getItem("userName")||"";
let userEmail=localStorage.getItem("userEmail")||"";
let addr=localStorage.getItem("addr")||"tu";
let habits=JSON.parse(localStorage.getItem("habits")||'{"total":0,"topics":{},"hours":{},"langs":{},"words":0}');
const TOPICS={"Maths":["math","fraction","calcul","equation","nombre","addition","multiplication"],"Python / Code":["python","code","programme","html","javascript","bug","fonction"],"Français":["francais","grammaire","conjugaison","orthographe","texte","redaction"],"Histoire / Géo":["histoire","geographie","pays","capitale","guerre","congo"],"Sciences":["science","physique","chimie","biologie","atome","energie"],"Anglais":["anglais","english","translate","traduis"],"Sport":["sport","football","match","joueur"],"Musique":["musique","chanson","chant"],"Santé":["sante","maladie","medecin","douleur"],"Téléphone / Réseau":["telephone","reseau","internet","wifi","application","whatsapp"]};
function learn(text){
let t=text.toLowerCase();
habits.total++;habits.words+=text.split(/\\s+/).length;
let h=new Date().getHours();
let moment=h<12?"le matin":h<18?"l'après-midi":h<22?"le soir":"la nuit";
habits.hours[moment]=(habits.hours[moment]||0)+1;
let lang=/\\b(the|what|how|hello|please|is|are|you)\\b/.test(t)?"anglais":/\\b(habari|asante|jambo|tafadhali)\\b/.test(t)?"swahili":"français";
habits.langs[lang]=(habits.langs[lang]||0)+1;
for(let topic in TOPICS)if(TOPICS[topic].some(w=>t.includes(w)))habits.topics[topic]=(habits.topics[topic]||0)+1;
localStorage.setItem("habits",JSON.stringify(habits))}
function topOf(obj){return Object.entries(obj).sort((a,b)=>b[1]-a[1])}
function habitsSummary(){
if(!habits.total)return "";
let topics=topOf(habits.topics).slice(0,3).map(x=>x[0]+" ("+x[1]+" fois)").join(", ");
let moment=topOf(habits.hours)[0];
let lang=topOf(habits.langs)[0];
let avg=Math.round(habits.words/habits.total);
return "Habitudes de l'utilisateur, apprises de ses "+habits.total+" questions : sujets fréquents : "+(topics||"variés")+". Il vient surtout "+(moment?moment[0]:"")+". Langue habituelle : "+(lang?lang[0]:"français")+". Questions d'environ "+avg+" mots, donc "+(avg<8?"réponds plutôt court et direct":"tu peux expliquer en détail")+". Adapte-toi à ces habitudes naturellement, sans les réciter."}
function showHabits(){
if(!habits.total){$("habitsText").textContent="Corneille n'a encore rien appris. Pose-lui quelques questions et reviens voir ici.";return}
let lines=["Questions posées : "+habits.total,""];
let topics=topOf(habits.topics);
lines.push(topics.length?"Tes sujets préférés :":"Tes sujets : variés");
topics.forEach(x=>lines.push("• "+x[0]+" : "+x[1]+" fois"));
lines.push("");
topOf(habits.hours).forEach(x=>lines.push("Tu viens "+x[0]+" : "+x[1]+" fois"));
lines.push("");
topOf(habits.langs).forEach(x=>lines.push("Langue "+x[0]+" : "+x[1]+" fois"));
lines.push("");
lines.push("Longueur moyenne de tes questions : "+Math.round(habits.words/habits.total)+" mots");
$("habitsText").textContent=lines.join("\\n")}
$("memoryBtn").onclick=()=>{closeSide();showHabits();$("memoryPanel").classList.add("open")};
$("closeNotes").onclick=()=>$("memoryPanel").classList.remove("open");
$("clearHabits").onclick=()=>{if(!confirm("Effacer tout ce que Corneille a appris de tes habitudes ?"))return;habits={"total":0,"topics":{},"hours":{},"langs":{},"words":0};localStorage.setItem("habits",JSON.stringify(habits));showHabits()};
$("securityBtn").onclick=()=>{closeSide();$("secResult").textContent="";$("securityPanel").classList.add("open")};
$("closeSec").onclick=()=>$("securityPanel").classList.remove("open");
$("analyzeBtn").onclick=()=>{
let t=$("secInput").value.trim();if(!t)return alert("Colle d'abord un lien ou un message");
$("securityPanel").classList.remove("open");
send("🛡️ Analyse de sécurité. Voici un lien ou un message que j'ai reçu :\\n\\n"+t+"\\n\\nDis-moi clairement : est-ce que ça ressemble à une arnaque ou à un piège ? Quels sont les signes suspects ? Qu'est-ce que je dois faire et ne pas faire ? Ne clique sur aucun lien.")};
$("pwdBtn").onclick=()=>{
let p=$("pwdInput").value;if(!p)return;
let score=0,conseils=[];
if(p.length>=8)score++;else conseils.push("au moins 8 caractères");
if(p.length>=12)score++;
if(/[A-Z]/.test(p)&&/[a-z]/.test(p))score++;else conseils.push("des majuscules et des minuscules");
if(/[0-9]/.test(p))score++;else conseils.push("des chiffres");
if(/[^A-Za-z0-9]/.test(p))score++;else conseils.push("un symbole comme ! ou #");
let niveau=["Très faible 🔴","Faible 🔴","Moyen 🟠","Bon 🟢","Très bon 🟢","Excellent 🟢"][score];
$("secResult").textContent="Force : "+niveau+(conseils.length?" — Ajoute "+conseils.join(", ")+".":" — Rien à changer.");
$("pwdInput").value=""};
$("nameInput").value=userName;
$("emailInput").value=userEmail;
$("gmailBtn").onclick=()=>{
let e=$("emailInput").value.trim().toLowerCase();
if(!e){$("emailInput").focus();$("emailInput").placeholder="Écris ton adresse @gmail.com";return}
if(!e.endsWith("@gmail.com"))return alert("Cette adresse ne se termine pas par @gmail.com");
userEmail=e;localStorage.setItem("userEmail",userEmail);
alert("Gmail enregistré : "+userEmail+"\\nChoisis maintenant Professeur ou Ami pour continuer.")};
function renderAddr(){document.querySelectorAll(".addr").forEach(b=>b.classList.toggle("active",b.dataset.a===addr))}
renderAddr();
document.querySelectorAll(".addr").forEach(b=>b.onclick=()=>{addr=b.dataset.a;renderAddr()});
if(!persona)$("start").classList.add("open");
document.querySelectorAll(".choice").forEach(b=>b.onclick=()=>{
let e=$("emailInput").value.trim().toLowerCase();
if(e&&!e.includes("@"))return alert("Cette adresse mail n'est pas correcte");
persona=b.dataset.p;userName=$("nameInput").value.trim();userEmail=e;
localStorage.setItem("persona",persona);
localStorage.setItem("userName",userName);
localStorage.setItem("userEmail",userEmail);
localStorage.setItem("addr",addr);
$("start").classList.remove("open");render()});
$("personaBtn").onclick=()=>{closeSide();$("nameInput").value=userName;$("emailInput").value=userEmail;renderAddr();$("start").classList.add("open")};
const FONTS=["Inter","Roboto","Poppins","Montserrat","Open Sans","Lato","Nunito","Quicksand","Playfair Display","Merriweather","JetBrains Mono"];
function setFont(n){document.documentElement.style.setProperty("--font","'"+n+"'");localStorage.setItem("font",n);document.querySelectorAll("#fonts button").forEach(b=>b.classList.toggle("active",b.textContent===n))}
FONTS.forEach(n=>{let b=document.createElement("button");b.textContent=n;b.style.fontFamily="'"+n+"'";b.onclick=()=>{setFont(n);$("fonts").classList.remove("open")};$("fonts").appendChild(b)});
setFont(localStorage.getItem("font")||"Inter");
const MODELS=[["openai/gpt-oss-20b","Corneille Rapide","Répond vite, pour tous les jours"],["openai/gpt-oss-120b","Corneille Intelligent","Plus fort, un peu plus lent"],["llama-3.3-70b-versatile","Corneille Llama","Bon en français et en code"]];
let model=localStorage.getItem("model")||MODELS[0][0];
function renderModels(){$("models").innerHTML="";MODELS.forEach(m=>{let b=document.createElement("button");b.className=m[0]===model?"active":"";b.innerHTML=m[1]+"<small>"+m[2]+"</small>";b.onclick=()=>{model=m[0];localStorage.setItem("model",model);renderModels();$("models").classList.remove("open")};$("models").appendChild(b)})}
renderModels();
$("fontBtn").onclick=e=>{e.stopPropagation();$("fonts").classList.toggle("open");$("models").classList.remove("open")};
$("modelBtn").onclick=e=>{e.stopPropagation();$("models").classList.toggle("open");$("fonts").classList.remove("open")};
document.addEventListener("click",e=>{
if(!$("fonts").contains(e.target))$("fonts").classList.remove("open");
if(!$("models").contains(e.target))$("models").classList.remove("open")});
function setTheme(t){document.body.classList.toggle("light",t==="light");$("themeBtn").textContent=t==="light"?"🌙":"☀️";localStorage.setItem("theme",t)}
setTheme(localStorage.getItem("theme")||"dark");
$("themeBtn").onclick=()=>setTheme(document.body.classList.contains("light")?"dark":"light");
function closeSide(){$("side").classList.remove("open");$("overlay").classList.remove("open");$("search").value=""}
$("menu").onclick=()=>{$("side").classList.add("open");$("overlay").classList.add("open")};
$("overlay").onclick=closeSide;
let chats=JSON.parse(localStorage.getItem("chats")||"[]"),curId=null;
const save=()=>localStorage.setItem("chats",JSON.stringify(chats));
const cur=()=>chats.find(c=>c.id===curId);
$("mailBtn").onclick=()=>{
let c=cur();if(!c||!c.messages.length)return alert("Ce chat est vide");
if(!userEmail){closeSide();$("emailInput").value="";$("start").classList.add("open");return alert("Ajoute d'abord ton adresse mail")}
let txt=c.messages.map(m=>(m.role==="user"?(userName||"Moi"):"Corneille")+" :\n"+m.content).join("\n\n").slice(0,6000);
location.href="mailto:"+userEmail+"?subject="+encodeURIComponent("Corneille : "+c.title)+"&body="+encodeURIComponent(txt)};
$("exportBtn").onclick=()=>{
let data=JSON.stringify({chats:chats,persona:persona,userName:userName,userEmail:userEmail,habits:habits,addr:addr,model:model,theme:localStorage.getItem("theme"),font:localStorage.getItem("font")},null,2);
let a=document.createElement("a");
a.href=URL.createObjectURL(new Blob([data],{type:"application/json"}));
a.download="corneille-sauvegarde.json";a.click();
alert("Sauvegarde téléchargée : corneille-sauvegarde.json")};
$("importBtn").onclick=()=>$("importFile").click();
$("importFile").onchange=()=>{let f=$("importFile").files[0];if(!f)return;
f.text().then(t=>{try{let d=JSON.parse(t);
if(!confirm("Remplacer tes chats actuels par la sauvegarde ?"))return;
chats=d.chats||[];curId=chats.length?chats[0].id:null;
if(d.persona){persona=d.persona;localStorage.setItem("persona",persona)}
if(d.userName!==undefined){userName=d.userName;localStorage.setItem("userName",userName)}
if(d.userEmail!==undefined){userEmail=d.userEmail;localStorage.setItem("userEmail",userEmail)}
if(d.habits){habits=d.habits;localStorage.setItem("habits",JSON.stringify(habits))}
if(d.addr){addr=d.addr;localStorage.setItem("addr",addr)}
if(d.model){model=d.model;localStorage.setItem("model",model);renderModels()}
if(d.theme)setTheme(d.theme);
if(d.font)setFont(d.font);
save();render();closeSide();alert("Sauvegarde restaurée !")}
catch(e){alert("Ce fichier n'est pas une sauvegarde Corneille")}})};
function newChat(){let c={id:Date.now(),title:"Nouveau chat",messages:[]};chats.unshift(c);curId=c.id;save();render();closeSide()}
$("search").oninput=render;
function render(){
let q=$("search").value.toLowerCase();
$("hist").innerHTML="";
chats.filter(c=>c.title.toLowerCase().includes(q)||c.messages.some(m=>m.content.toLowerCase().includes(q))).forEach(c=>{
let r=document.createElement("div");r.className="row";
let b=document.createElement("button");b.className="chat"+(c.id===curId?" active":"");b.textContent=c.title;
b.onclick=()=>{curId=c.id;render();closeSide()};
let ren=document.createElement("button");ren.className="ren";ren.textContent="✏️";
ren.onclick=()=>{let t=prompt("Nouveau nom du chat :",c.title);if(t&&t.trim()){c.title=t.trim();save();render()}};
let d=document.createElement("button");d.className="del";d.textContent="🗑";
d.onclick=()=>{if(!confirm("Supprimer ce chat ?"))return;chats=chats.filter(x=>x.id!==c.id);curId=chats.length?chats[0].id:null;if(!chats.length)return newChat();save();render()};
r.append(b,ren,d);$("hist").appendChild(r)});
let c=cur();
if(!c||!c.messages.length){let hello=userName?"Bonjour, "+userName+" !":"Par où commencer ?";
let fav=topOf(habits.topics)[0];
let extra=fav?"<button data-q='Donne-moi un exercice de "+fav[0]+"'>⭐ "+fav[0]+"</button>":"";
$("msgs").innerHTML="<div id=wel><h1>"+hello+"</h1><div class=sugg>"+extra+"<button data-q='Explique-moi les réseaux simplement'>💡 Expliquer simplement</button><button data-q='Aide-moi à écrire un texte'>✍️ Écrire un texte</button><button data-q='Aide-moi en Python'>💻 Python</button></div></div>";
document.querySelectorAll(".sugg button").forEach(b=>b.onclick=()=>send(b.dataset.q));return}
$("msgs").innerHTML="";
c.messages.forEach(m=>{let d=document.createElement("div");d.className="msg "+m.role;
if(m.role==="user"){let s=document.createElement("span");s.textContent=m.content;d.appendChild(s)}
else{let s=document.createElement("div");s.className="md";s.innerHTML=window.marked?marked.parse(m.content):m.content;d.appendChild(s);
let a=document.createElement("div");a.className="actions";
let cp=document.createElement("button");cp.className="act";cp.textContent="📋 Copier";cp.onclick=()=>{navigator.clipboard.writeText(m.content);cp.textContent="✓ Copié";setTimeout(()=>cp.textContent="📋 Copier",1500)};
let li=document.createElement("button");li.className="act";li.textContent="🔊 Écouter";li.onclick=()=>{if(speechSynthesis.speaking){speechSynthesis.cancel();li.textContent="🔊 Écouter";return}let u=new SpeechSynthesisUtterance(m.content);u.lang="fr-FR";u.onend=()=>li.textContent="🔊 Écouter";li.textContent="⏹ Arrêter";speechSynthesis.speak(u)};
a.append(cp,li);d.appendChild(a)}
$("msgs").appendChild(d)});
$("msgs").scrollTop=999999}
let attached="",attachedImg="";
$("attachBtn").onclick=()=>$("file").click();
$("file").onchange=()=>{let f=$("file").files[0];if(!f)return;
if(f.type.startsWith("image/")){let rd=new FileReader();rd.onload=()=>{attachedImg=rd.result;$("preview").src=rd.result;$("preview").style.display="block"};rd.readAsDataURL(f)}
else f.text().then(t=>{attached=" [Fichier "+f.name+"] "+t.slice(0,8000);$("fileName").style.display="block";$("fileName").textContent="📎 "+f.name+" (appuie pour retirer)";$("fileName").onclick=()=>{attached="";$("fileName").style.display="none"}})};
const wait=ms=>new Promise(r=>setTimeout(r,ms));
async function send(text,img){
learn(text);
if(!cur())newChat();let c=cur();
c.messages.push({role:"user",content:text});
if(c.title==="Nouveau chat")c.title=text.slice(0,28);
let pending={role:"assistant",content:"⏳ Corneille réfléchit..."};
c.messages.push(pending);
save();render();
let hist=c.messages.slice(0,-2).concat([{role:"user",content:text}]);
let msgs=img?hist.slice(0,-1).concat([{role:"user",content:[{type:"text",text:text},{type:"image_url",image_url:{url:img}}]}]):hist;
for(let essai=1;essai<=60;essai++){
try{
let r=await fetch("/api/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({messages:msgs,model:model,persona:persona,userName:userName,addr:addr,habits:habitsSummary()})});
if(!r.ok)throw new Error("serveur");
let data=await r.json();
pending.content=data.reply;save();render();return data.reply;
}catch(e){
if(essai===60){pending.content="⚠️ Pas de connexion. Vérifie ton internet, puis renvoie ta question.";save();render();return pending.content}
pending.content="⚠️ Pas de connexion, nouvel essai dans 2 secondes... ("+essai+"/60)";
save();render();await wait(2000);
}}}
$("new").onclick=newChat;
$("form").onsubmit=async e=>{e.preventDefault();let t=$("input").value.trim();if(!t&&!attached&&!attachedImg)return;$("input").value="";let full=(t||"Décris cette image")+attached,img=attachedImg;attached="";attachedImg="";$("preview").style.display="none";$("fileName").style.display="none";await send(full,img)};
$("micBtn").onclick=()=>{let R=window.SpeechRecognition||window.webkitSpeechRecognition;if(!R)return alert("Micro non disponible");
let r=new R();r.lang="fr-FR";$("input").placeholder="🎤 Parle maintenant...";
r.onresult=e=>$("input").value=e.results[0][0].transcript;
r.onerror=e=>alert("Micro erreur : "+e.error);
r.onend=()=>$("input").placeholder="Posez une question";r.start()};
let vOpen=false,rec=null,analyser=null,stream=null,wave=0;
function anim(){if(!vOpen)return;let lv=0;
if(analyser){let d=new Uint8Array(analyser.frequencyBinCount);analyser.getByteFrequencyData(d);lv=d.reduce((a,b)=>a+b,0)/d.length/90}
if(speechSynthesis.speaking)lv=Math.max(lv,.3+Math.random()*.5);
lv=Math.min(lv,1);wave+=.03+lv*.12;
let ctx=$("orb").getContext("2d");
ctx.clearRect(0,0,600,600);
for(let k=0;k<3;k++){
ctx.beginPath();
for(let i=0;i<=140;i++){
let a=i/140*Math.PI*2;
let r=185+Math.sin(a*3+wave*2+k)*14+Math.sin(a*5-wave*3+k*2)*10+lv*55*Math.sin(a*4+wave*4);
let x=300+Math.cos(a)*r,y=300+Math.sin(a)*r;
i?ctx.lineTo(x,y):ctx.moveTo(x,y)}
ctx.closePath();
let g=ctx.createLinearGradient(80,80,520,520);
g.addColorStop(0,"#ff2fb3");g.addColorStop(.45,"#8b5cf6");g.addColorStop(1,"#22d3ee");
ctx.strokeStyle=g;ctx.lineWidth=5-k;ctx.globalAlpha=.95-k*.3;
ctx.shadowColor="#a855f7";ctx.shadowBlur=28+lv*45;ctx.stroke()}
ctx.globalAlpha=1;
requestAnimationFrame(anim)}
function listen(){if(!vOpen)return;
let R=window.SpeechRecognition||window.webkitSpeechRecognition;
if(!R){$("vSt").textContent="Micro non disponible";return}
rec=new R();rec.lang="fr-FR";rec.interimResults=true;$("vSt").textContent="Je t'écoute...";
rec.onresult=async e=>{let txt="";for(let r of e.results)txt+=r[0].transcript;$("vTx").textContent=txt;
if(e.results[e.results.length-1].isFinal&&txt.trim()){rec.stop();$("vSt").textContent="Corneille réfléchit...";
try{let reply=await send(txt.trim());$("vTx").textContent=reply;$("vSt").textContent="Corneille parle...";let u=new SpeechSynthesisUtterance(reply);u.lang="fr-FR";u.onend=listen;speechSynthesis.speak(u)}catch(x){$("vSt").textContent="Erreur, réessaie";setTimeout(listen,1200)}}};
rec.onerror=e=>{$("vSt").textContent="Erreur micro : "+e.error};
try{rec.start()}catch(x){}}
$("voiceBtn").onclick=async()=>{vOpen=true;$("voice").classList.add("open");$("vTx").textContent="Parle, l'anneau va bouger avec ta voix";
try{stream=await navigator.mediaDevices.getUserMedia({audio:true});let ctx=new AudioContext();analyser=ctx.createAnalyser();analyser.fftSize=256;ctx.createMediaStreamSource(stream).connect(analyser)}catch(x){}
anim();listen()};
$("closeV").onclick=()=>{vOpen=false;$("voice").classList.remove("open");speechSynthesis.cancel();if(rec)try{rec.stop()}catch(x){}if(stream)stream.getTracks().forEach(t=>t.stop());analyser=null};
$("orb").onclick=()=>{speechSynthesis.cancel();listen()};
if(chats.length){curId=chats[0].id;render()}else newChat();
if("serviceWorker" in navigator)navigator.serviceWorker.register("/sw.js");
let mr=null,chunks=[];
async function transcrire(blob){let fd=new FormData();fd.append("audio",blob,"a.webm");let r=await fetch("/api/transcribe",{method:"POST",body:fd});let j=await r.json();alert(JSON.stringify(j));return j.text||""}
$("micBtn").onclick=async()=>{
 if(mr&&mr.state=="recording"){mr.stop();return}
 let s=await navigator.mediaDevices.getUserMedia({audio:true});
 mr=new MediaRecorder(s);chunks=[];
 mr.ondataavailable=e=>chunks.push(e.data);
 mr.onstop=async()=>{s.getTracks().forEach(t=>t.stop());let txt=await transcrire(new Blob(chunks,{type:"audio/webm"}));let inp=document.querySelector("[placeholder*=question]");if(inp&&txt){inp.value=txt;inp.focus()}};
 mr.start();alert("Je t'écoute... appuie encore sur le micro pour arrêter");
};
</script></body></html>
"""
@app.route("/")
def home(): return HTML
@app.route("/api/chat",methods=["POST"])
def chat():
 m=request.json.get("messages",[])
 model=request.json.get("model","openai/gpt-oss-20b")
 persona=request.json.get("persona","ami")
 name=request.json.get("userName","").strip()
 addr=request.json.get("addr","tu")
 habits=request.json.get("habits","").strip()[:1000]
 if any(isinstance(x.get("content"),list) for x in m): model="meta-llama/llama-4-scout-17b-16e-instruct"
 if persona=="professeur":
  role="Tu es un professeur patient. Tu expliques pas a pas, avec des exemples, des titres et des listes. Tu poses parfois une petite question pour verifier si l eleve a compris."
 else:
  role="Tu es un ami chaleureux. Tu parles simplement et tu es encourageant."
 if addr=="vous":
  role+=" IMPORTANT : tu dois toujours vouvoyer l utilisateur, jamais le tutoyer, quand tu parles francais."
 else:
  role+=" Tu tutoies l utilisateur quand tu parles francais."
 if name:
  role+=" Le prenom de l utilisateur est "+name+". Appelle-le par son prenom de temps en temps, naturellement, pas a chaque phrase."
 if habits:
  role+=" "+habits
 langue=" LANGUE : reponds toujours dans la meme langue que la derniere question de l utilisateur. Question en francais, reponse en francais. Question en anglais, reponse en anglais. Question en swahili, reponse en swahili. Exception : si l utilisateur demande une traduction ou demande de repondre dans une langue precise, par exemple traduis en anglais, dis-le en swahili, reponds en anglais, alors reponds dans la langue demandee, meme si sa question est dans une autre langue."
 couleur=" Quand on te demande un texte en couleur, en tres grand, en petit, centre, ou avec un fond colore, ecris-le DIRECTEMENT en HTML dans ta reponse, jamais dans un bloc de code. Exemple pour un prenom en tres grand et en bleu : <div style='text-align:center'><span style='color:#38bdf8;font-size:48px;font-weight:bold'>Corneille</span></div> . Tu peux utiliser color, font-size, font-weight, font-style:italic, background, text-align:center et border-radius dans l attribut style."
 fautes=" L utilisateur peut faire des fautes d orthographe, ecrire en abrege ou melanger les mots. Devine toujours ce qu il voulait dire grace au contexte et reponds normalement a sa vraie question, sans te moquer de lui et sans corriger ses fautes, sauf s il te demande de corriger. Si tu n es vraiment pas sure du sens, reformule gentiment en une courte phrase, par exemple : Tu veux dire ... ? puis donne quand meme ta meilleure reponse."
 sys={"role":"system","content":"Tu es Corneille, assistant personnel. "+role+" Utilise le markdown quand c est utile : titres, gras, listes, tableaux, blocs de code."+langue+couleur+fautes+" En mode vocal, reponds court."}
 try:
  r=requests.post("https://api.groq.com/openai/v1/chat/completions",headers={"Content-Type":"application/json","Authorization":"Bearer "+CLE},json={"model":model,"messages":[sys]+m},timeout=60)
  d=r.json();reply=d["choices"][0]["message"]["content"] if "choices" in d else "Erreur Groq : "+d.get("error",{}).get("message","")
 except Exception as e:
  reply="Erreur : "+str(e)
 return jsonify({"reply":reply})
@app.route("/manifest.json")
def manifest():
    return jsonify(name="Corneille",short_name="Corneille",start_url="/",display="standalone",background_color="#111111",theme_color="#111111",icons=[{"src":"/icon-192.png","sizes":"192x192","type":"image/png","purpose":"any maskable"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}])

@app.route("/sw.js")
def sw():
    return app.response_class("self.addEventListener('fetch',e=>{e.respondWith(fetch(e.request).catch(()=>caches.match(e.request)))})",mimetype="application/javascript")

@app.route("/icon-<int:n>.png")
def icon(n):
    import zlib,struct,math
    if n not in (192,512):
        n=192
    raw=b""
    for y in range(n):
        row=bytearray()
        for x in range(n):
            d=math.hypot(x-n/2,y-n/2)
            c=(0,140,255) if n*.30<d<n*.40 and not (x>n*.62 and abs(y-n/2)<n*.09) else (17,17,17)
            row+=bytes(c)
        raw+=b"\x00"+bytes(row)
    def chunk(t,data):
        return struct.pack(">I",len(data))+t+data+struct.pack(">I",zlib.crc32(t+data)&0xffffffff)
    png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",n,n,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw))+chunk(b"IEND",b"")
    return app.response_class(png,mimetype="image/png")
@app.route("/api/transcribe",methods=["POST"])
def transcribe():
 f=request.files.get("audio")
 if not f: return {"text":""}
 r=requests.post("https://api.groq.com/openai/v1/audio/transcriptions",headers={"Authorization":"Bearer "+CLE},files={"file":("audio.webm",f.read(),"audio/webm")},data={"model":"whisper-large-v3-turbo","language":"fr"},timeout=60)
 return {"text":r.json().get("text","")}
 if __name__=="__main__":
    app.run(host="0.0.0.0",port=int(os.environ.get("PORT",5000)))
