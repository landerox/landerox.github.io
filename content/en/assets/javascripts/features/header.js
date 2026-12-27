/** Header behaviors: repository link target and logo turn. */
import { reducedMotion } from "./env.js";

export function setupRepoLinkTarget() {
  for (const anchor of document.querySelectorAll("a.md-source")) {
    anchor.setAttribute("target", "_blank");
    anchor.setAttribute("rel", "noopener noreferrer");
  }
}

/** One slow logo turn per hover or keyboard focus; a started turn finishes. */
export function setupLogoTurn() {
  for (const logo of document.querySelectorAll(".md-header__button.md-logo")) {
    if (logo.dataset.turnBound) continue;
    logo.dataset.turnBound = "true";
    const turn = () => {
      if (reducedMotion.matches || logo.classList.contains("is-turning"))
        return;
      logo.classList.add("is-turning");
    };
    // A tap navigates home, so only a hovering pointer turns the logo.
    logo.addEventListener("pointerenter", (event) => {
      if (event.pointerType !== "touch") turn();
    });
    logo.addEventListener("focus", () => {
      if (logo.matches(":focus-visible")) turn();
    });
    // A cancelled turn (the logo hidden mid-turn) must not replay later.
    for (const type of ["animationend", "animationcancel"])
      logo.addEventListener(type, () => logo.classList.remove("is-turning"));
  }
}
