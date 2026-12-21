/* Assurelo : simulateurs des pages dédiées (même calcul que la page d'accueil).
   Les taux du mois sont recopiés dans la page (bloc #sim-data) à chaque mise à jour. */
(() => {
  const $ = s => document.querySelector(s);
  const D = JSON.parse($("#sim-data").textContent), f = $("#simf"), mode = f.dataset.mode;
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
  const ty = s => String(s).replace(/(\d) (?=\d)/g, "$1\u202f").replace(/ ([:;!?%€])/g, "\u00a0$1");
  const num = (v, d = 2) => Number(v).toLocaleString("fr-FR", {minimumFractionDigits: d, maximumFractionDigits: d});
  const pc = v => num(v) + "\u00a0%";
  const eur = v => Math.round(v).toLocaleString("fr-FR") + "\u00a0€";
  const kf = (t, n) => { const r = t / 100 / 12; return r ? r / (1 - (1 + r) ** -n) : 1 / n; };
  const rateFor = d => (D.lignes.find(l => l.d === d) || D.lignes[D.lignes.length - 1]).v;
  const v = id => Math.max(0, parseFloat($(id).value) || 0);
  const AVERT = "Simulation indicative, sans valeur d'offre de prêt : assurance calculée sur le capital initial, hors frais de garantie et de dossier. Attention ! Un crédit coûte de l'argent et doit être remboursé. Vérifiez vos capacités de remboursement avant de vous engager.";
  const AVERT_ASS = "Taux d'assurance d'exemple, à remplacer par ceux de vos devis. Calcul sur le capital initial ; un contrat calculé sur le capital restant dû coûte moins cher en fin de prêt. Le nouveau contrat doit offrir des garanties équivalentes à celles exigées par la banque.";

  function setRates() {
    if (!$("#s-tx")) return;
    const d = +$("#s-dur").value;
    $("#s-tx").value = rateFor(d).toFixed(2);
    $("#s-note").textContent = ty(`Taux prérempli : taux moyen du marché sur ${d} ans en ${D.mois}. Vous pouvez le modifier.`);
  }

  function calc() {
    const yrs = +$("#s-dur").value, n = yrs * 12;
    const tx = $("#s-tx") ? v("#s-tx") : 0, as = $("#s-ass") ? v("#s-ass") : 0;
    const k = kf(tx, n), a = as / 100 / 12;
    const usure = D.usure[yrs >= 20 ? 2 : yrs >= 10 ? 1 : 0];
    let lib, main, rows, warn = AVERT, alert = "";
    if (mode === "men") {
      const C = v("#s-mnt"), Mc = C * k, Ma = C * a;
      lib = "Votre mensualité, assurance comprise"; main = eur(Mc + Ma);
      rows = [["Dont assurance", eur(Ma) + " /mois"], ["Revenus nets conseillés (35 %)", eur((Mc + Ma) / .35) + " /mois"],
              ["Coût des intérêts", eur(Mc * n - C)], ["Coût de l'assurance", eur(Ma * n)], ["Coût total du crédit", eur(Mc * n - C + Ma * n)]];
      const aa = as / 100 / 12;
      $("#r-tab").innerHTML = D.lignes.map(l => {
        const nn = l.d * 12, m1 = C * kf(l.v, nn), m2 = C * aa;
        return `<tr><td>${l.d} ans</td><td>${pc(l.v)}</td><td>${eur(m1 + m2)}</td><td>${eur(m1 * nn - C + m2 * nn)}</td></tr>`;
      }).join("");
      $("#r-tabl").textContent = ty(`Pour ${eur(C)} empruntés, aux taux moyens de ${D.mois}, assurance de ${pc(as)} par an comprise.`);
    } else if (mode === "cap") {
      const M = v("#s-rev") * .35 - v("#s-chg"), C = M > 0 ? M / (k + a) : 0, Mc = C * k, Ma = C * a;
      lib = "Vous pouvez emprunter environ"; main = eur(C);
      rows = [["Budget total avec votre apport", eur(C + v("#s-app"))], ["Mensualité, assurance comprise", eur(Mc + Ma)],
              ["Coût des intérêts", eur(Mc * n - C)], ["Coût de l'assurance", eur(Ma * n)]];
      warn = "Taux d'endettement maximal de 35 %, assurance comprise. " + warn;
    } else {
      const C = v("#s-mnt"), b = C * v("#s-ab") / 100 * yrs, d = C * v("#s-ad") / 100 * yrs;
      lib = "Votre économie estimée sur la durée du prêt"; main = eur(Math.max(0, b - d));
      rows = [["Coût avec l'assurance de la banque", eur(b)], ["Coût avec une assurance déléguée", eur(d)],
              ["Économie par mois", eur(Math.max(0, b - d) / n)]];
      warn = AVERT_ASS;
    }
    if (mode !== "ass" && tx + as > usure - .3)
      alert = `Attention : avec ces taux, le TAEG risque d'approcher le taux d'usure (${pc(usure)}). Parlons-en.`;
    $("#r-lib").textContent = lib; $("#r-main").textContent = main;
    $("#r-dl").innerHTML = rows.map(([t, x]) => `<dt>${esc(ty(t))}</dt><dd>${x}</dd>`).join("");
    $("#r-alert").textContent = ty(alert); $("#r-warn").textContent = ty(warn);
  }

  $("#s-dur").addEventListener("change", () => { setRates(); calc(); });
  f.addEventListener("input", calc);
  calc();
})();
