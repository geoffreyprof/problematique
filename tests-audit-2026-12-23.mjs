// Tests des correctifs audit 23 decembre 2026. Aucun navigateur : donnees reelles
// extraites des fichiers + logique du correctif executee avec un DOM minimal.
import fs from "fs";
import vm from "vm";

const LANGS = ["fr", "en", "de", "pt", "es"];
let pass = 0, fail = 0;
const ok = (cond, msg) => { if (cond) pass++; else { fail++; console.log("ECHEC:", msg); } };

function extractBalanced(s, startIdx) {
  let i = s.indexOf("{", startIdx), d = 0, inStr = false, esc = false;
  for (let j = i; j < s.length; j++) {
    const c = s[j];
    if (inStr) { if (esc) esc = false; else if (c === "\\") esc = true; else if (c === '"') inStr = false; }
    else if (c === '"') inStr = true;
    else if (c === "{") d++;
    else if (c === "}") { d--; if (!d) return s.slice(i, j + 1); }
  }
  throw new Error("accolades");
}
function loadData(lang) {
  const s = fs.readFileSync(new URL(lang === "fr" ? "./index.html" : `./${lang}/index.html`, import.meta.url), "utf8");
  const ctx = { console };
  ctx.C = (n, fr, en) => ({ n, fr: fr.join("\n"), en: en.join("\n") });
  vm.createContext(ctx);
  const run = code => vm.runInContext(code, ctx);
  run("var EXEMPLES = " + extractBalanced(s, s.indexOf("const EXEMPLES")) + ";");
  for (const m of s.matchAll(/Object\.assign\(EXEMPLES, \{/g))
    run("Object.assign(EXEMPLES, " + extractBalanced(s, m.index) + ");");
  const fi = s.indexOf("const FRANCE");
  if (fi >= 0) {
    run("var FRANCE = " + extractBalanced(s, fi) + ";");
    run('Object.entries(FRANCE).forEach(([d,e]) => { if(EXEMPLES[d]) EXEMPLES[d].push(e); });');
  }
  if (ctx.EXEMPLES["Psychologie"] && ctx.EXEMPLES["Sociologie"] && ctx.EXEMPLES["Sciences de l'éducation"])
    run('EXEMPLES["Ma discipline n\'est pas là"] = [EXEMPLES["Psychologie"][0], EXEMPLES["Sociologie"][0], EXEMPLES["Sciences de l\'éducation"][0]];');
  run("var PLANS = " + extractBalanced(s, s.indexOf("const PLANS")) + ";");
  for (const m of s.matchAll(/Object\.assign\(PLANS, \{/g))
    run("Object.assign(PLANS, " + extractBalanced(s, m.index) + ");");
  return { EXEMPLES: ctx.EXEMPLES, PLANS: ctx.PLANS, html: s };
}

/* ---- Priorite 1 : les 16 sujets de l'audit + toutes les disciplines ---- */
const AUDIT = ["Psychologie", "Sociologie", "Criminologie", "Sciences de l'éducation"];
for (const lang of LANGS) {
  const { EXEMPLES, PLANS } = loadData(lang);
  let topics = 0, matched = 0, flagged = 0;
  for (const [disc, list] of Object.entries(EXEMPLES)) {
    list.forEach((e, idx) => {
      topics++;
      const hasPlan = !!PLANS[disc];
      const mismatch = !hasPlan || idx !== 0; // meme regle que le correctif
      if (mismatch) flagged++; else matched++;
      ok(hasPlan ? !!PLANS[disc].sujet : true, `${lang} ${disc} plan sans sujet`);
    });
  }
  console.log(`${lang}: ${Object.keys(EXEMPLES).length} disciplines, ${topics} sujets, ${matched} avec plan correspondant, ${flagged} signales sans plan correspondant, ${Object.keys(PLANS).length} plans`);
  if (lang === "fr") {
    for (const d of AUDIT) {
      const list = EXEMPLES[d];
      console.log(`  ${d}: ${list.length} sujets, plan: ${PLANS[d] ? PLANS[d].sujet : "ABSENT"}`);
      list.forEach((e, i) => console.log(`    ${i + 1}. ${e.t} -> ${i === 0 && PLANS[d] ? "plan correspondant" : "signale, pas de plan pour ce sujet"}`));
      ok(list.length === 4, `fr ${d} devrait avoir 4 sujets, vu ${list.length}`);
      ok(!!PLANS[d], `fr ${d} plan absent`);
    }
  }
}

/* ---- DOM minimal pour executer le correctif ---- */
class El {
  constructor(tag = "div") { this.tagName = tag; this.children = []; this.style = {}; this.dataset = {};
    this._html = ""; this.textContent = ""; this.hidden = false; this.listeners = {}; this.attrs = {}; }
  set innerHTML(v) { this._html = v;
    for (const m of v.matchAll(/id="([^"]+)"/g)) { const e = new El("button"); e.id = m[1]; registry.set(m[1], e); } }
  get innerHTML() { return this._html; }
  setAttribute(k, v) { this.attrs[k] = v; }
  getAttribute(k) { return this.attrs[k]; }
  addEventListener(t, f) { (this.listeners[t] ||= []).push(f); }
  click() { (this.listeners.click || []).forEach(f => f({ target: this })); }
  insertAdjacentElement(pos, el) { if (el.id) registry.set(el.id, el); this.children.push(el); }
  appendChild(el) { this.children.push(el); return el; }
  remove() { if (this.id) registry.delete(this.id); }
  scrollIntoView() {}
  querySelector() { return null; }
}
let registry = new Map();
function runPatch(lang, setup) {
  registry = new Map();
  const { EXEMPLES, PLANS, html } = loadData(lang);
  const patch = html.match(/\/\* ===== Correctifs audit[\s\S]*?\n\}\)\(\);/)[0];
  const listeners = [];
  const store = setup.store || {};
  const ctx = {
    console, setInterval: () => 0,
    EXEMPLES, PLANS,
    exDisc: setup.exDisc || "Psychologie", exIdx: setup.exIdx || 0,
    data: setup.data || { question: "Comment le sommeil des etudiants qui travaillent de nuit influence-t-il leurs resultats ?" },
    plan: setup.plan || { sujet: "Mon sujet personnel", op: "en", typed: true,
      concepts: [{ n: "Sommeil", fr: "sommeil", en: "sleep" }, { n: "", fr: "", en: "" }, { n: "", fr: "", en: "" }, { n: "", fr: "", en: "" }] },
    tree: setup.tree || { step: 4, appr: "quali", src: "parler", sub: "un", tools: ["entrevue"], vars: { entrevue: "Semi-dirigee" } },
    METH_EX: { Psychologie: [
      { a: "mixte", t: ["questionnaire", "entrevue"], v: ["Mixte", "Semi-dirigee"], c: "Questionnaire puis entrevues." },
      { a: "quanti", t: ["questionnaire"], v: ["Ferme"], c: "Questionnaire ferme." },
      { a: "quali", t: ["entrevue"], v: ["Semi-dirigee"], c: "Entrevues." }] },
    TOOLS: [{ id: "questionnaire", nom: "Questionnaire" }, { id: "entrevue", nom: "Entrevue" }],
    localStorage: { getItem: k => store[k] ?? null, setItem: (k, v) => { store[k] = v; } },
    location: { hash: setup.hash || "#methodologie", href: "" },
    navigator: { clipboard: { writeText: async () => {} } },
  };
  ctx.window = ctx;
  ctx.document = {
    getElementById: id => registry.get(id) || null,
    createElement: t => new El(t),
    addEventListener: (t, f, cap) => listeners.push({ t, f, cap }),
    querySelector: sel => sel === ".lang-switch" ? ctx._sw : null,
    querySelectorAll: () => [],
    head: new El("head"),
  };
  ctx._sw = new El("div");
  ctx.planHasContent = () => !!(ctx.plan.sujet || "").trim() || ctx.plan.concepts.some(c => (c.n || "").trim());
  ctx.psave = () => { store.__plan = JSON.stringify(ctx.plan); };
  ctx.loadPlanExample = () => { const ex = PLANS[ctx.exDisc] || PLANS["Psychologie"];
    ctx.plan = { sujet: ex.sujet, op: "en", typed: true, concepts: ex.concepts.concat([{ n: "", fr: "", en: "" }]).slice(0, 4) }; };
  ctx.exPath = e => e.a === "mixte" ? { appr: "mixte", src: "qf", sub: null }
    : e.a === "quanti" ? { appr: "quanti", src: "many", sub: "non" } : { appr: "quali", src: "parler", sub: "un" };
  ctx.goStep = n => { ctx.tree.step = n; };
  ctx.methParas = () => ctx.tree.appr ? ["<p>Methode actuelle : entrevue semi-dirigee.</p>"] : null;
  ctx.projetParts = () => ({ probTxt: ["Ma problematique."], methTxt: ["Ma methode."], C: [], fr: "x", en: "y" });
  const btn = new El("button"); btn.id = "planExample"; registry.set("planExample", btn);
  const copy = new El("button"); copy.id = "copyProjet"; registry.set("copyProjet", copy);
  vm.createContext(ctx);
  vm.runInContext(patch, ctx);
  const fire = target => { let prevented = false;
    listeners.filter(l => l.t === "click").forEach(l => l.f({ target, preventDefault: () => prevented = true, stopPropagation: () => {} }));
    return prevented; };
  return { ctx, registry, fire, btn, store };
}
const fakeTarget = (sel, dataset = {}, attrs = {}) => {
  const el = new El("button"); el.dataset = dataset; el.attrs = attrs; el.href = attrs.href;
  return { closest: q => q === sel ? el : null };
};

/* Priorite 1 et 2b : apercu sans ecrasement, application explicite, origine */
{
  const { ctx, registry, fire, btn } = runPatch("fr", { exIdx: 1 });
  ok(btn.textContent.includes("anxiété d'examen"), "fr bouton nomme par le theme: " + btn.textContent);
  const note = registry.get("planExNote");
  ok(note && !note.hidden && note.textContent.includes("réseaux sociaux"), "fr sujet sans plan signale: " + (note && note.textContent));
  const before = JSON.stringify(ctx.plan);
  fire(fakeTarget("#planExample"));
  ok(JSON.stringify(ctx.plan) === before, "fr apercu plan: brouillon inchange");
  const prev = registry.get("exPreview");
  ok(prev && prev.innerHTML.includes("ne porte pas sur le sujet"), "fr apercu avertit du mauvais theme");
  registry.get("exKeep").click();
  ok(JSON.stringify(ctx.plan) === before, "fr garder mon plan: brouillon inchange");
  fire(fakeTarget("#planExample"));
  registry.get("exApply").click();
  ok(ctx.plan.fromExample === true && ctx.plan.exSujet.includes("anxiété"), "fr application explicite marque l'origine");
  const warn = registry.get("eqOriginWarn");
  ok(warn && warn.innerHTML.includes("vient encore du plan d'exemple"), "fr avertissement origine pres de la copie");
  ctx.data.question = "Une autre question ?";
  vm.runInContext("1", ctx); // declenche rien; refresh via interval simule ci-dessous
}
/* Priorite 2a : trois essais de methode sans confirmation, brouillon identique */
{
  const { ctx, registry, fire } = runPatch("fr", {});
  const before = JSON.stringify(ctx.tree);
  for (let i = 0; i < 3; i++) {
    fire(fakeTarget("[data-mex]", { mex: String(i) }));
    ok(JSON.stringify(ctx.tree) === before, `fr essai methode ${i + 1}: arbre inchange pendant l'apercu`);
    const p = registry.get("methPreview");
    ok(p && p.innerHTML.includes("lecture seule") && p.innerHTML.includes("Ta méthode actuelle"), `fr apercu methode ${i + 1} montre actuel et nouveau`);
    registry.get("methBack").click();
    ok(JSON.stringify(ctx.tree) === before, `fr essai methode ${i + 1}: retour sans changement`);
  }
  fire(fakeTarget("[data-mex]", { mex: "0" }));
  registry.get("methApply").click();
  ok(ctx.tree.appr === "mixte" && ctx.tree.fromExample === true, "fr application methode explicite seulement");
}
/* Priorite 3 : langue, avertissement, section preservee, brouillon autre langue */
for (const lang of ["en", "de"]) {
  const store = { "prof20-problematique-v1": JSON.stringify({ sujet: "Mon sujet en francais" }) };
  const { ctx, registry, fire } = runPatch(lang, { store, data: { sujet: "My topic" } });
  const a = fakeTarget(".lang-switch a[hreflang]", {}, { hreflang: "fr", href: "../" });
  const prevented = fire(a);
  ok(prevented, lang + " changement de langue intercepte quand brouillon present");
  const p = registry.get("langWarn");
  ok(p && p.innerHTML.length > 40, lang + " avertissement affiche: " + (p && p.innerHTML.slice(0, 120)));
  registry.get("langGo").click();
  ok(ctx.location.href === "../#methodologie", lang + " section preservee: " + ctx.location.href);
  const r2 = runPatch(lang, { store, data: {},
    plan: { sujet: "", op: "en", typed: true, concepts: [{ n: "", fr: "", en: "" }] },
    tree: { step: 0, appr: null, src: null, sub: null, tools: null, vars: {} } });
  ok(r2.registry.has("otherDraft"), lang + " brouillon francais annonce a l'arrivee");
  ok(r2.ctx.__auditFix.storedDraft("fr") === true, lang + " storedDraft fr detecte");
}
console.log(`\nResultat: ${pass} reussis, ${fail} echoues`);
process.exit(fail ? 1 : 0);
