/** Enhance authored HTML without removing its no-JavaScript reading path. */
import { element, button } from "./workbench-dom.js";
import { searchGlossary } from "./glossary-core.js";
import { loadGlossary } from "./glossary-data.js";
import { createGlossaryControls, glossaryStrings } from "./glossary-controls.js";
import { parseToolHash } from "./share-core.js";

let dispose;
export function mountGlossaryPage(root, locale) {
  dispose?.();
  const host = document.querySelector("[data-glossary-page]");
  if (!host) return;
  const t = glossaryStrings[locale] || glossaryStrings.en;
  const controlsHost = host.querySelector(".glossary-page-controls");
  const results = host.querySelector(".glossary-entries");
  const entries = [...results.querySelectorAll(".glossary-entry")];
  const byId = new Map(entries.map((entry) => [entry.dataset.termId, entry]));
  let terms;
  let loading = false;
  let printing = false;
  let alive = true;
  controlsHost.replaceChildren();
  results.id = "glossary-page-results";
  const controls = createGlossaryControls(controlsHost, locale, "glossary-page", render);
  const empty = element("p", { class: "glossary-empty", hidden: "" }, t.empty);
  controlsHost.append(empty);

  // Keep the DOM in reading order without detaching cards already in place.
  function show(ordered) {
    const visible = new Set(ordered);
    for (const entry of entries) {
      const hidden = !visible.has(entry);
      if (entry.hidden !== hidden) entry.hidden = hidden;
    }
    let next = results.firstElementChild;
    for (const entry of ordered) {
      while (next?.hidden) next = next.nextElementSibling;
      if (entry === next) next = next.nextElementSibling;
      else results.insertBefore(entry, next);
    }
    empty.hidden = ordered.length > 0;
  }
  function render() {
    if (printing) return;
    const query = controls.search.value.trim();
    // The generated page already contains every term and its domain.
    if (!query || !terms) {
      const selected = controls.category === "all"
        ? entries
        : entries.filter((entry) => entry.dataset.category === controls.category);
      show(selected);
      const retry = controlsHost.querySelector(".glossary-retry");
      if (!query) {
        retry?.remove();
        controls.count(selected.length, entries.length);
      } else if (!retry) {
        if (loading) controls.status.textContent = t.loading;
        else load();
      }
      return;
    }
    // A cached page and a newer catalog can disagree; only built entries count.
    const matches = searchGlossary(terms, query, controls.category, locale)
      .filter(({ term }) => byId.has(term.id));
    show(matches.map(({ term }) => byId.get(term.id)));
    controls.count(matches.length, entries.length, matches.some((match) => match.approximate));
  }
  function reveal(focus = false) {
    const { id } = parseToolHash(window.location.hash);
    if (!byId.has(id)) return;
    controls.reset(false);
    const target = document.getElementById(id);
    if (focus) {
      target.tabIndex = -1;
      target.focus({ preventScroll: true });
    }
    target.scrollIntoView({ block: "start", behavior: "instant" });
  }
  // Instant navigation pushes in-page fragments without `hashchange`; Modern
  // reports every accepted navigation, unchanged fragments included, on
  // location$. A related link to a filtered-out term clears the filter.
  const page = window.location.pathname;
  const onNavigate = () => {
    if (window.location.pathname === page) reveal(true);
  };
  const navigation = window.location$?.subscribe(onNavigate);
  const beforePrint = () => {
    printing = true;
    show(entries);
  };
  const afterPrint = () => {
    printing = false;
    render();
  };
  window.addEventListener("hashchange", onNavigate);
  window.addEventListener("beforeprint", beforePrint);
  window.addEventListener("afterprint", afterPrint);
  dispose = () => {
    alive = false;
    navigation?.unsubscribe();
    window.removeEventListener("hashchange", onNavigate);
    window.removeEventListener("beforeprint", beforePrint);
    window.removeEventListener("afterprint", afterPrint);
  };
  async function load() {
    loading = true;
    controls.status.textContent = t.loading;
    controlsHost.querySelector(".glossary-retry")?.remove();
    try {
      terms = await loadGlossary(root);
    } catch {
      if (!alive || !controls.search.value.trim()) return;
      controls.status.textContent = t.pageError;
      const retry = button(t.retry, { class: "console-primary-button glossary-retry" });
      retry.addEventListener("click", load);
      controlsHost.append(retry);
      return;
    } finally {
      loading = false;
    }
    if (alive) render();
  }
  render();
  reveal();
}
