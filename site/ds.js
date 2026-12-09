// Renders a direction's design-system spec sheet from its live tokens (shared by all 3 directions).
// Usage: <div id="ds" data-colors="--bg --ink ..." data-type="display:Display|h2:Heading 2|..."></div>
(() => {
  const root = document.getElementById("ds"); if (!root) return;
  const cs = getComputedStyle(document.documentElement);
  const v = n => cs.getPropertyValue(n).trim();
  const groups = JSON.parse(root.dataset.colors);
  let html = "";
  for (const [group, names] of Object.entries(groups)) {
    html += `<h3 class="ds-h">${group}</h3><div class="ds-swatches">` + names.map(n =>
      `<figure class="ds-sw"><span style="background:var(${n})"></span><figcaption><b>${n.replace("--", "")}</b><code>${v(n)}</code></figcaption></figure>`).join("") + `</div>`;
  }
  root.querySelector("[data-slot=colors]").innerHTML = html;
  const rows = root.dataset.type.split("|").map(s => s.split(":"));
  root.querySelector("[data-slot=type]").innerHTML = rows.map(([k, label]) => {
    const probe = document.createElement("div"); probe.className = "t-" + k; probe.textContent = "Beat the worst UIs"; document.body.appendChild(probe);
    const s = getComputedStyle(probe); const spec = `${s.fontFamily.split(",")[0].replace(/"/g, "")} · ${s.fontWeight} · ${parseFloat(s.fontSize)}px / ${(parseFloat(s.lineHeight) / parseFloat(s.fontSize) || 0).toFixed(2)}`;
    probe.remove();
    return `<div class="ds-type"><div class="t-${k}">${label}</div><code>${spec}</code></div>`;
  }).join("");
})();
