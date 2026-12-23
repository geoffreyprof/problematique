#!/usr/bin/env python3
"""Correctifs audit du 23 decembre 2026, priorites 1 a 3.
A lancer depuis la racine du depot : francais a la racine, en/de/pt/es en sous-dossiers."""
import json, pathlib

ROOT = pathlib.Path(__file__).parent

T = {
"fr": {
 "seePlan":"Voir le plan d'exemple : ",
 "noPlanTopic":"Il n'y a pas encore de plan d'exemple pour le sujet choisi : ",
 "onlyPlan":"Le seul plan de cette discipline porte sur : ",
 "noPlanDisc":"Il n'y a pas encore de plan d'exemple pour cette discipline. Le plan propose porte sur : ",
 "previewTitle":"Apercu du plan d'exemple",
 "concepts":"Concepts du plan : ",
 "replaceWarn":"Si tu appliques ce plan, il remplacera ce que tu as ecrit dans ton plan de concepts. Pour le moment, rien n'est change.",
 "applyPlan":"Appliquer ce plan a mon projet",
 "keepMine":"Garder mon plan",
 "mismatch":"Attention : ce plan ne porte pas sur le sujet que tu as choisi.","slotOther":"Exemple d'un autre sujet, ",
 "methPreview":"Apercu de l'exemple de methode",
 "methNothing":"Rien n'est encore change dans ton projet. Cet apercu est en lecture seule.",
 "currentMeth":"Ta methode actuelle : ",
 "noMeth":"tu n'as pas encore choisi de methode.",
 "newMeth":"Methode de l'exemple : ",
 "applyMeth":"Appliquer cette methode a mon projet",
 "backMine":"Revenir a mon projet",
 "eqFromEx":"Attention : ton equation vient encore du plan d'exemple : ",
 "eqFromEx2":"Verifie qu'elle parle bien de ta question avant de copier.",
 "qChanged":"Ta question a change depuis le chargement de cet exemple.",
 "methFromEx":"Attention : ta methodologie vient d'un exemple. Verifie qu'elle repond bien a ta question avant de copier.",
 "copyNoEq":"Copier mon projet sans l'equation d'exemple",
 "copied":"Copie sans l'equation d'exemple.",
 "langWarnA":"Ton brouillon en ","langWarnB":" reste disponible ici, dans cette langue. Tu peux le copier avant de passer en ",
 "langWarnC":", ou revenir en ","langWarnD":" pour le retrouver. Il ne sera pas efface.",
 "langGo":"Continuer en ","langStay":"Rester ici",
 "otherDraftA":"Tu as un brouillon enregistre en ","otherDraftB":". Il est toujours la, dans cette langue. ",
 "otherDraftLink":"Retrouver ce brouillon",
 "names":{"fr":"francais","en":"anglais","de":"allemand","pt":"portugais","es":"espagnol"}},
"en": {
 "seePlan":"See the example plan: ",
 "noPlanTopic":"There is no example plan yet for the topic you chose: ",
 "onlyPlan":"The only plan for this discipline is about: ",
 "noPlanDisc":"There is no example plan yet for this discipline. The plan offered is about: ",
 "previewTitle":"Preview of the example plan",
 "concepts":"Concepts in the plan: ",
 "replaceWarn":"If you apply this plan, it will replace what you wrote in your concept plan. For now, nothing has changed.",
 "applyPlan":"Apply this plan to my project",
 "keepMine":"Keep my plan",
 "mismatch":"Careful: this plan is not about the topic you chose.","slotOther":"Example from another topic, ",
 "methPreview":"Preview of the method example",
 "methNothing":"Nothing has changed in your project yet. This preview is read only.",
 "currentMeth":"Your current method: ",
 "noMeth":"you have not chosen a method yet.",
 "newMeth":"Method in the example: ",
 "applyMeth":"Apply this method to my project",
 "backMine":"Back to my project",
 "eqFromEx":"Careful: your search string still comes from the example plan: ",
 "eqFromEx2":"Check that it matches your question before copying.",
 "qChanged":"Your question has changed since this example was loaded.",
 "methFromEx":"Careful: your methodology comes from an example. Check that it fits your question before copying.",
 "copyNoEq":"Copy my project without the example search string",
 "copied":"Copied without the example search string.",
 "langWarnA":"Your draft in ","langWarnB":" stays available here, in this language. You can copy it before switching to ",
 "langWarnC":", or come back to ","langWarnD":" to find it again. It will not be deleted.",
 "langGo":"Continue in ","langStay":"Stay here",
 "otherDraftA":"You have a draft saved in ","otherDraftB":". It is still there, in that language. ",
 "otherDraftLink":"Find that draft",
 "names":{"fr":"French","en":"English","de":"German","pt":"Portuguese","es":"Spanish"}},
"de": {
 "seePlan":"Beispielplan ansehen: ",
 "noPlanTopic":"Für das gewählte Thema gibt es noch keinen Beispielplan: ",
 "onlyPlan":"Der einzige Plan für dieses Fach handelt von: ",
 "noPlanDisc":"Für dieses Fach gibt es noch keinen Beispielplan. Der angebotene Plan handelt von: ",
 "previewTitle":"Vorschau des Beispielplans",
 "concepts":"Konzepte des Plans: ",
 "replaceWarn":"Wenn du diesen Plan übernimmst, ersetzt er, was du in deinem Konzeptplan geschrieben hast. Im Moment ist nichts geändert.",
 "applyPlan":"Diesen Plan in mein Projekt übernehmen",
 "keepMine":"Meinen Plan behalten",
 "mismatch":"Achtung: Dieser Plan handelt nicht von dem Thema, das du gewählt hast.","slotOther":"Beispiel zu einem anderen Thema, ",
 "methPreview":"Vorschau des Methodenbeispiels",
 "methNothing":"In deinem Projekt ist noch nichts geändert. Diese Vorschau ist nur zum Lesen.",
 "currentMeth":"Deine aktuelle Methode: ",
 "noMeth":"du hast noch keine Methode gewählt.",
 "newMeth":"Methode des Beispiels: ",
 "applyMeth":"Diese Methode in mein Projekt übernehmen",
 "backMine":"Zurück zu meinem Projekt",
 "eqFromEx":"Achtung: Deine Suchanfrage kommt noch aus dem Beispielplan: ",
 "eqFromEx2":"Prüfe vor dem Kopieren, ob sie zu deiner Frage passt.",
 "qChanged":"Deine Frage hat sich geändert, seit dieses Beispiel geladen wurde.",
 "methFromEx":"Achtung: Deine Methodik kommt aus einem Beispiel. Prüfe vor dem Kopieren, ob sie zu deiner Frage passt.",
 "copyNoEq":"Mein Projekt ohne die Beispiel-Suchanfrage kopieren",
 "copied":"Ohne die Beispiel-Suchanfrage kopiert.",
 "langWarnA":"Dein Entwurf auf ","langWarnB":" bleibt hier verfügbar, in dieser Sprache. Du kannst ihn kopieren, bevor du zu ",
 "langWarnC":" wechselst, oder zu ","langWarnD":" zurückkommen, um ihn wiederzufinden. Er wird nicht gelöscht.",
 "langGo":"Weiter auf ","langStay":"Hier bleiben",
 "otherDraftA":"Du hast einen Entwurf auf ","otherDraftB":" gespeichert. Er ist noch da, in dieser Sprache. ",
 "otherDraftLink":"Diesen Entwurf wiederfinden",
 "names":{"fr":"Französisch","en":"Englisch","de":"Deutsch","pt":"Portugiesisch","es":"Spanisch"}},
"pt": {
 "seePlan":"Ver o plano de exemplo: ",
 "noPlanTopic":"Ainda não há plano de exemplo para o tema escolhido: ",
 "onlyPlan":"O único plano desta disciplina trata de: ",
 "noPlanDisc":"Ainda não há plano de exemplo para esta disciplina. O plano oferecido trata de: ",
 "previewTitle":"Prévia do plano de exemplo",
 "concepts":"Conceitos do plano: ",
 "replaceWarn":"Se você aplicar este plano, ele substituirá o que você escreveu no seu plano de conceitos. Por enquanto, nada foi alterado.",
 "applyPlan":"Aplicar este plano ao meu projeto",
 "keepMine":"Manter meu plano",
 "mismatch":"Atenção: este plano não trata do tema que você escolheu.","slotOther":"Exemplo de outro tema, ",
 "methPreview":"Prévia do exemplo de método",
 "methNothing":"Nada foi alterado no seu projeto ainda. Esta prévia é só para leitura.",
 "currentMeth":"Seu método atual: ",
 "noMeth":"você ainda não escolheu um método.",
 "newMeth":"Método do exemplo: ",
 "applyMeth":"Aplicar este método ao meu projeto",
 "backMine":"Voltar ao meu projeto",
 "eqFromEx":"Atenção: sua equação ainda vem do plano de exemplo: ",
 "eqFromEx2":"Confira se ela combina com a sua pergunta antes de copiar.",
 "qChanged":"Sua pergunta mudou desde que este exemplo foi carregado.",
 "methFromEx":"Atenção: sua metodologia vem de um exemplo. Confira se ela combina com a sua pergunta antes de copiar.",
 "copyNoEq":"Copiar meu projeto sem a equação de exemplo",
 "copied":"Copiado sem a equação de exemplo.",
 "langWarnA":"Seu rascunho em ","langWarnB":" continua disponível aqui, neste idioma. Você pode copiá-lo antes de passar para ",
 "langWarnC":", ou voltar ao ","langWarnD":" para reencontrá-lo. Ele não será apagado.",
 "langGo":"Continuar em ","langStay":"Ficar aqui",
 "otherDraftA":"Você tem um rascunho salvo em ","otherDraftB":". Ele continua lá, nesse idioma. ",
 "otherDraftLink":"Reencontrar esse rascunho",
 "names":{"fr":"francês","en":"inglês","de":"alemão","pt":"português","es":"espanhol"}},
"es": {
 "seePlan":"Ver el plan de ejemplo: ",
 "noPlanTopic":"Todavía no hay plan de ejemplo para el tema elegido: ",
 "onlyPlan":"El único plan de esta disciplina trata de: ",
 "noPlanDisc":"Todavía no hay plan de ejemplo para esta disciplina. El plan ofrecido trata de: ",
 "previewTitle":"Vista previa del plan de ejemplo",
 "concepts":"Conceptos del plan: ",
 "replaceWarn":"Si aplicas este plan, reemplazará lo que escribiste en tu plan de conceptos. Por ahora, nada ha cambiado.",
 "applyPlan":"Aplicar este plan a mi proyecto",
 "keepMine":"Conservar mi plan",
 "mismatch":"Atención: este plan no trata del tema que elegiste.","slotOther":"Ejemplo de otro tema, ",
 "methPreview":"Vista previa del ejemplo de método",
 "methNothing":"Todavía no ha cambiado nada en tu proyecto. Esta vista previa es solo de lectura.",
 "currentMeth":"Tu método actual: ",
 "noMeth":"todavía no elegiste un método.",
 "newMeth":"Método del ejemplo: ",
 "applyMeth":"Aplicar este método a mi proyecto",
 "backMine":"Volver a mi proyecto",
 "eqFromEx":"Atención: tu ecuación todavía viene del plan de ejemplo: ",
 "eqFromEx2":"Comprueba que coincide con tu pregunta antes de copiar.",
 "qChanged":"Tu pregunta cambió desde que se cargó este ejemplo.",
 "methFromEx":"Atención: tu metodología viene de un ejemplo. Comprueba que coincide con tu pregunta antes de copiar.",
 "copyNoEq":"Copiar mi proyecto sin la ecuación de ejemplo",
 "copied":"Copiado sin la ecuación de ejemplo.",
 "langWarnA":"Tu borrador en ","langWarnB":" sigue disponible aquí, en este idioma. Puedes copiarlo antes de pasar al ",
 "langWarnC":", o volver al ","langWarnD":" para encontrarlo. No se borrará.",
 "langGo":"Continuar en ","langStay":"Quedarme aquí",
 "otherDraftA":"Tienes un borrador guardado en ","otherDraftB":". Sigue ahí, en ese idioma. ",
 "otherDraftLink":"Encontrar ese borrador",
 "names":{"fr":"francés","en":"inglés","de":"alemán","pt":"portugués","es":"español"}},
}
# French visible strings with proper accents (kept separate to avoid encoding slips above)
T["fr"].update({
 "noPlanDisc":"Il n'y a pas encore de plan d'exemple pour cette discipline. Le plan proposé porte sur : ",
 "previewTitle":"Aperçu du plan d'exemple",
 "replaceWarn":"Si tu appliques ce plan, il remplacera ce que tu as écrit dans ton plan de concepts. Pour le moment, rien n'est changé.",
 "applyPlan":"Appliquer ce plan à mon projet",
 "methPreview":"Aperçu de l'exemple de méthode",
 "methNothing":"Rien n'est encore changé dans ton projet. Cet aperçu est en lecture seule.",
 "currentMeth":"Ta méthode actuelle : ",
 "noMeth":"tu n'as pas encore choisi de méthode.",
 "newMeth":"Méthode de l'exemple : ",
 "applyMeth":"Appliquer cette méthode à mon projet",
 "backMine":"Revenir à mon projet",
 "eqFromEx":"Attention : ton équation vient encore du plan d'exemple : ",
 "eqFromEx2":"Vérifie qu'elle parle bien de ta question avant de copier.",
 "qChanged":"Ta question a changé depuis le chargement de cet exemple.",
 "methFromEx":"Attention : ta méthodologie vient d'un exemple. Vérifie qu'elle répond bien à ta question avant de copier.",
 "copyNoEq":"Copier mon projet sans l'équation d'exemple",
 "copied":"Copié sans l'équation d'exemple.",
 "langWarnD":" pour le retrouver. Il ne sera pas effacé.",
 "otherDraftA":"Tu as un brouillon enregistré en ",
 "otherDraftB":". Il est toujours là, dans cette langue. ",
 "names":{"fr":"français","en":"anglais","de":"allemand","pt":"portugais","es":"espagnol"},
})

JS = r"""
/* ===== Correctifs audit 23 decembre 2026 : exemples, brouillon, langues ===== */
(function(){
"use strict";
const T = __T__;
const LANG = "__LANG__";
const $ = id => document.getElementById(id);
const escH = s => String(s||"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
function planEx(){ try { return PLANS[exDisc] || null; } catch(e){ return null; } }
function planFallback(){ try { return PLANS[exDisc] || PLANS["Psychologie"]; } catch(e){ return null; } }
function topicTitle(){ try { return (EXEMPLES[exDisc] && EXEMPLES[exDisc][exIdx] || {}).t || ""; } catch(e){ return ""; } }
function mismatch(){ return !planEx() || exIdx !== 0; }

/* --- Priorite 1 : bouton nomme par le theme, sujets sans plan signales --- */
function refreshPlanBtn(){
  const btn = $("planExample"); if(!btn) return;
  const ex = planFallback(); if(!ex) return;
  const label = T.seePlan + ex.sujet;
  if(btn.textContent !== label) btn.textContent = label;
  let note = $("planExNote");
  if(!note){ note = document.createElement("p"); note.id = "planExNote"; note.className = "tree-hint"; note.setAttribute("role","status");
    btn.insertAdjacentElement("afterend", note); }
  let txt = "";
  if(!planEx()) txt = T.noPlanDisc + ex.sujet + ".";
  else if(exIdx !== 0) txt = T.noPlanTopic + "« " + topicTitle() + " ». " + T.onlyPlan + ex.sujet + ".";
  if(note.textContent !== txt) note.textContent = txt;
  note.hidden = !txt;
}
function closePanel(id){ const p = $(id); if(p) p.remove(); }
function showPlanPreview(){
  closePanel("exPreview");
  const ex = planFallback(); if(!ex) return;
  const btn = $("planExample");
  const p = document.createElement("div"); p.id = "exPreview"; p.className = "audit-fix-panel"; p.setAttribute("role","group");
  p.innerHTML = "<h4>" + escH(T.previewTitle) + "</h4>"
    + "<p><b>" + escH(ex.sujet) + "</b></p>"
    + "<p>" + escH(T.concepts) + ex.concepts.map(c => escH(c.n)).join(" · ") + "</p>"
    + (mismatch() ? "<p><b>" + escH(T.mismatch) + "</b></p>" : "")
    + "<p>" + escH(T.replaceWarn) + "</p>"
    + '<button type="button" class="btn" id="exApply">' + escH(T.applyPlan) + "</button> "
    + '<button type="button" class="btn ghost" id="exKeep">' + escH(T.keepMine) + "</button>";
  btn.insertAdjacentElement("afterend", p);
  $("exKeep").addEventListener("click", () => closePanel("exPreview"));
  $("exApply").addEventListener("click", () => {
    loadPlanExample();
    try { plan.fromExample = true; plan.exSujet = ex.sujet; plan.exQuestion = (data.question || "").trim(); psave(); } catch(e){}
    closePanel("exPreview"); refreshWarnings();
  });
  p.scrollIntoView({block:"nearest"});
}
document.addEventListener("click", e => {
  if(e.target.closest && e.target.closest("#planExample")){
    e.preventDefault(); e.stopPropagation(); showPlanPreview();
  }
}, true);

/* --- Priorite 2a : exemple de methode en lecture seule avant application --- */
function currentMethText(){
  try { const ps = methParas(); if(ps && ps.length){ const d = document.createElement("div"); d.innerHTML = ps[0]; return d.textContent.trim(); } } catch(e){}
  return "";
}
function showMethPreview(i, anchor){
  closePanel("methPreview");
  const e = METH_EX[exDisc][i]; if(!e) return;
  const meth = e.t.map((id,k) => { const t = TOOLS.find(x => x.id === id); return (t ? t.nom : id) + (e.v[k] ? " (" + e.v[k].toLowerCase() + ")" : ""); }).join(", ");
  const cur = currentMethText();
  const p = document.createElement("div"); p.id = "methPreview"; p.className = "audit-fix-panel"; p.setAttribute("role","group");
  p.innerHTML = "<h4>" + escH(T.methPreview) + "</h4>"
    + "<p>" + escH(T.methNothing) + "</p>"
    + "<p><b>" + escH(T.currentMeth) + "</b>" + escH(cur || T.noMeth) + "</p>"
    + "<p><b>" + escH(T.newMeth) + "</b>" + escH(meth) + "</p>"
    + "<p>" + escH(e.c) + "</p>"
    + '<button type="button" class="btn" id="methApply">' + escH(T.applyMeth) + "</button> "
    + '<button type="button" class="btn ghost" id="methBack">' + escH(T.backMine) + "</button>";
  anchor.insertAdjacentElement("afterend", p);
  $("methBack").addEventListener("click", () => closePanel("methPreview"));
  $("methApply").addEventListener("click", () => {
    tree = Object.assign({}, tree, exPath(e), { tools:null, vars:{}, fromExample:true });
    e.t.forEach((id,k) => { if(e.v[k]) tree.vars[id] = e.v[k]; });
    closePanel("methPreview"); goStep(4); refreshWarnings();
  });
  p.scrollIntoView({block:"nearest"});
}
document.addEventListener("click", e => {
  const b = e.target.closest && e.target.closest("[data-mex]");
  if(b){ e.preventDefault(); e.stopPropagation(); showMethPreview(+b.dataset.mex, b); }
}, true);

/* --- Priorite 2b : origine signalee pres de la copie, copie sans equation d'exemple --- */
function warnBox(id, anchorEl){
  let w = $(id);
  if(!w && anchorEl){ w = document.createElement("div"); w.id = id; w.className = "audit-fix-warn"; w.setAttribute("role","status");
    anchorEl.insertAdjacentElement("beforebegin", w); }
  return w;
}
function refreshWarnings(){
  try {
    if(plan && plan.fromExample && !planHasContent()){ plan.fromExample = false; psave(); }
    const w = warnBox("eqOriginWarn", $("copyProjet"));
    if(w){
      let html = "";
      if(plan && plan.fromExample){
        html = "<p><b>" + escH(T.eqFromEx + "« " + (plan.exSujet || "") + " ». ") + "</b>" + escH(T.eqFromEx2) + "</p>";
        if(plan.exQuestion && (data.question || "").trim() && (data.question || "").trim() !== plan.exQuestion)
          html += "<p>" + escH(T.qChanged) + "</p>";
        html += '<button type="button" class="btn ghost" id="copyNoEq">' + escH(T.copyNoEq) + "</button> <span id=\"copyNoEqStatus\" role=\"status\"></span>";
      }
      if(tree && tree.fromExample && currentMethText())
        html += "<p><b>" + escH(T.methFromEx) + "</b></p>";
      if(w.innerHTML !== html){ w.innerHTML = html;
        const b = $("copyNoEq");
        if(b) b.addEventListener("click", () => {
          const P = projetParts(); const parts = [];
          if(P.probTxt.length) parts.push(P.probTxt.join("\n\n"));
          if(P.methTxt) parts.push(P.methTxt.join("\n\n"));
          navigator.clipboard.writeText(parts.join("\n\n\n")).then(
            () => { const s = $("copyNoEqStatus"); if(s) s.textContent = T.copied; },
            () => {});
        });
      }
      w.hidden = !html;
    }
  } catch(e){}
}

/* --- Priorite 3 : changement de langue, brouillon annonce, section preservee --- */
const KEYS = { fr:"prof20-problematique-v1", en:"prof20-en-problematique-v1", de:"prof20-de-problematique-v1",
               pt:"prof20-pt-problematique-v1", es:"prof20-es-problematique-v1" };
function storedDraft(lang){
  try { const o = JSON.parse(localStorage.getItem(KEYS[lang]) || "{}");
    return Object.values(o).some(v => typeof v === "string" && v.trim()); } catch(e){ return false; }
}
function currentDraft(){
  try { return Object.values(data).some(v => typeof v === "string" && v.trim())
    || planHasContent() || !!(tree && tree.appr); } catch(e){ return false; }
}
document.addEventListener("click", e => {
  const a = e.target.closest && e.target.closest(".lang-switch a[hreflang]");
  if(!a) return;
  const target = a.getAttribute("hreflang");
  if(!currentDraft()){ if(location.hash && a.href.indexOf("#") < 0) a.href = a.href + location.hash; return; }
  e.preventDefault(); e.stopPropagation();
  closePanel("langWarn");
  const p = document.createElement("div"); p.id = "langWarn"; p.className = "audit-fix-panel"; p.setAttribute("role","alertdialog");
  p.innerHTML = "<p>" + escH(T.langWarnA + T.names[LANG] + T.langWarnB + T.names[target] + T.langWarnC + T.names[LANG] + T.langWarnD) + "</p>"
    + '<button type="button" class="btn" id="langGo">' + escH(T.langGo + T.names[target]) + "</button> "
    + '<button type="button" class="btn ghost" id="langStay">' + escH(T.langStay) + "</button>";
  const sw = document.querySelector(".lang-switch");
  if(sw) sw.insertAdjacentElement("afterend", p);
  $("langStay").addEventListener("click", () => closePanel("langWarn"));
  $("langGo").addEventListener("click", () => {
    location.href = a.href + (location.hash && a.href.indexOf("#") < 0 ? location.hash : "");
  });
  p.scrollIntoView({block:"nearest"});
}, true);
function otherDraftBanner(){
  if(currentDraft()) return;
  const other = Object.keys(KEYS).find(l => l !== LANG && storedDraft(l));
  if(!other) return;
  const sw = document.querySelector(".lang-switch"); if(!sw || $("otherDraft")) return;
  const link = sw.querySelector('a[hreflang="' + other + '"]');
  const p = document.createElement("p"); p.id = "otherDraft"; p.className = "audit-fix-warn"; p.setAttribute("role","status");
  p.innerHTML = escH(T.otherDraftA + T.names[other] + T.otherDraftB)
    + (link ? '<a href="' + link.getAttribute("href") + '">' + escH(T.otherDraftLink) + "</a>" : "");
  sw.insertAdjacentElement("afterend", p);
}
const style = document.createElement("style");
style.textContent = ".audit-fix-panel{border:2px solid currentColor;border-radius:12px;padding:14px 16px;margin:12px 0}"
  + ".audit-fix-panel h4{margin:0 0 8px}.audit-fix-warn{border-left:4px solid currentColor;padding:8px 12px;margin:12px 0}";
document.head.appendChild(style);
function refresh(){ refreshPlanBtn(); refreshWarnings();
  if(mismatch()) document.querySelectorAll(".slot-ex .ex-n").forEach(el => {
    if(el.textContent.indexOf(T.slotOther) !== 0) el.textContent = T.slotOther + el.textContent.charAt(0).toLowerCase() + el.textContent.slice(1);
  }); }
refresh(); otherDraftBanner();
setInterval(refresh, 700);
window.__auditFix = { mismatch, planFallback, topicTitle, storedDraft, currentDraft };
})();
"""

for lang in ["fr","en","de","pt","es"]:
    f = ROOT / "index.html" if lang == "fr" else ROOT / lang / "index.html"
    s = f.read_text(encoding="utf-8")
    if "Correctifs audit 23 decembre 2026" in s:
        print(lang, "deja applique"); continue
    js = JS.replace("__T__", json.dumps(T[lang], ensure_ascii=False)).replace("__LANG__", lang)
    block = "<script>\n" + js + "\n</script>\n"
    marker = '<script data-goatcounter'
    assert marker in s, lang
    s = s.replace(marker, block + marker, 1)
    f.write_text(s, encoding="utf-8")
    print(lang, "ok", len(s))
