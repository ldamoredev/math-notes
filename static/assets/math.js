/* Mathematics Atlas I — client-side typesetting pass.
 *
 * Every math element ships three things from the generator: the LaTeX source in
 * data-tex, a readable text alternative in aria-label, and the LaTeX source as
 * visible <code> so the page still means something without this script.
 *
 * This file only upgrades that fallback. It never invents content, and when
 * KaTeX cannot parse an expression the source stays on screen and the element
 * is marked so the failure is visible rather than silent.
 */
(function () {
  var nodes = document.querySelectorAll(".math[data-tex]");
  if (!nodes.length) return;

  function typeset() {
    if (typeof window.katex === "undefined") {
      document.documentElement.setAttribute("data-math", "unavailable");
      return;
    }
    var failed = 0;
    for (var i = 0; i < nodes.length; i++) {
      var el = nodes[i];
      var tex = el.getAttribute("data-tex");
      var display = el.getAttribute("data-display") === "1";
      try {
        var html = window.katex.renderToString(tex, {
          displayMode: display,
          throwOnError: true,
          strict: "ignore",
          output: "html",
        });
        // The rendered glyphs are decorative for assistive technology: the
        // wrapper already carries role="math" and a readable aria-label.
        el.innerHTML = '<span aria-hidden="true">' + html + "</span>";
        el.setAttribute("data-rendered", "1");
      } catch (e) {
        el.setAttribute("data-rendered", "error");
        failed++;
      }
    }
    document.documentElement.setAttribute("data-math", failed ? "partial" : "ready");
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", typeset);
  } else {
    typeset();
  }
})();
