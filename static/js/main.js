// Menu mobile
(function () {
  const btn = document.querySelector(".navtoggle");
  const nav = document.getElementById("menu");
  if (!btn || !nav) return;
  btn.addEventListener("click", function () {
    const open = nav.classList.toggle("is-open");
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    btn.textContent = open ? "Fermer" : "Menu";
  });
})();

// Feuille de calcul de la page d'accueil : avant / après le script
(function () {
  const sheet = document.querySelector("[data-sheet]");
  if (!sheet) return;

  const body = sheet.querySelector("[data-sheet-body]");
  const run = sheet.querySelector("[data-sheet-run]");
  const file = sheet.querySelector("[data-sheet-file]");
  const caption = sheet.querySelector("[data-sheet-caption]");

  const before = {
    html: body.innerHTML,
    file: file.textContent,
    caption: caption.innerHTML,
  };

  const clean = [
    ["2", "03/11/2026", "Rabat", "12 500,00"],
    ["3", "04/11/2026", "Rabat", "8 400,00"],
    ["4", "04/11/2026", "Casablanca", "à vérifier"],
    ["5", "", "", ""],
    ["6", "05/11/2026", "Casablanca", "15 200,00"],
    ["7", "à vérifier", "Tanger", "6 900,00"],
  ];

  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function cleanRow(r, i) {
    if (i === 3) {
      return '<tr class="gone"><th scope="row">5</th><td colspan="3">Doublon de la ligne 2 supprimé</td></tr>';
    }
    const cls = (v) => (v === "à vérifier" ? "bad" : "ok");
    return (
      '<tr><th scope="row">' + r[0] + "</th>" +
      '<td class="' + cls(r[1]) + '">' + r[1] + "</td>" +
      '<td class="' + cls(r[2]) + '">' + r[2] + "</td>" +
      '<td class="' + cls(r[3]) + '">' + r[3] + "</td></tr>"
    );
  }

  function showClean() {
    const rows = clean.map(cleanRow);
    const total =
      '<tr class="total"><th scope="row"></th><td>Total</td><td>3 agences</td><td>43 000,00 DH</td></tr>';

    if (reduce) {
      body.innerHTML = rows.join("") + total;
    } else {
      // Remplace les lignes une par une : on voit le script parcourir le fichier.
      const trs = body.querySelectorAll("tr");
      rows.forEach(function (html, i) {
        setTimeout(function () {
          const tmp = document.createElement("tbody");
          tmp.innerHTML = html;
          trs[i].replaceWith(tmp.firstElementChild);
          if (i === rows.length - 1) body.insertAdjacentHTML("beforeend", total);
        }, 140 * (i + 1));
      });
    }

    sheet.dataset.state = "clean";
    file.textContent = "rapport_agences_novembre.xlsx";
    caption.innerHTML =
      "<strong>0,4 seconde.</strong> Dates unifiées, doublon supprimé, deux valeurs signalées pour vérification, total calculé.";
    run.textContent = "Revoir le fichier d'origine";
    run.setAttribute("aria-pressed", "true");
  }

  function showBefore() {
    body.innerHTML = before.html;
    file.textContent = before.file;
    caption.innerHTML = before.caption;
    delete sheet.dataset.state;
    run.textContent = "Lancer le script";
    run.setAttribute("aria-pressed", "false");
  }

  run.addEventListener("click", function () {
    if (sheet.dataset.state === "clean") showBefore();
    else showClean();
  });
})();
