/* 01017 Discrete Mathematics — offline-first search and interaction. */
(function () {
  "use strict";

  var records = Array.isArray(window.DISCRETE_MATH_SEARCH_INDEX)
    ? window.DISCRETE_MATH_SEARCH_INDEX
    : Array.isArray(window.DM_SEARCH_INDEX)
      ? window.DM_SEARCH_INDEX
      : [];
  var exams = Array.isArray(window.DISCRETE_MATH_EXAMS)
    ? window.DISCRETE_MATH_EXAMS
    : [];
  var body = document.body;
  var rootPrefix = body ? body.dataset.rootPrefix || "" : "";

  function fold(value) {
    return String(value == null ? "" : value)
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase();
  }

  function termsFor(query) {
    return fold(query).split(/\s+/).filter(Boolean);
  }

  function recordText(record) {
    return fold(
      record.search_text ||
        record.text ||
        [record.title, record.snippet, (record.tags || []).join(" ")].join(" ")
    );
  }

  function recordCandidates(record) {
    var candidates = [];
    var fields = record.fields || {};
    Object.keys(fields).forEach(function (name) {
      var value = fields[name];
      if (Array.isArray(value)) {
        value.forEach(function (item) {
          if (String(item == null ? "" : item).trim()) {
            candidates.push(String(item));
          }
        });
      } else if (String(value == null ? "" : value).trim()) {
        candidates.push(String(value));
      }
    });
    if (record.snippet) candidates.push(String(record.snippet));
    return candidates;
  }

  function snippetFor(record, terms) {
    var best = null;
    recordCandidates(record).forEach(function (text) {
      var projection = foldWithMap(text);
      var hits = 0;
      var firstStart = null;
      var firstEnd = null;
      terms.forEach(function (term) {
        var match = projection.normalized.indexOf(term);
        if (match === -1) return;
        hits += 1;
        var start = projection.indexes[match];
        var end = projection.indexes[
          match + Math.max(term.length - 1, 0)
        ] + 1;
        if (firstStart === null || start < firstStart) {
          firstStart = start;
          firstEnd = end;
        }
      });
      if (!hits || firstStart === null) return;
      if (
        !best ||
        hits > best.hits ||
        (hits === best.hits && firstStart < best.start)
      ) {
        best = {
          text: text,
          hits: hits,
          start: firstStart,
          end: firstEnd
        };
      }
    });
    if (!best) return String(record.snippet || "");

    var contextStart = Math.max(0, best.start - 70);
    var contextEnd = Math.min(best.text.length, Math.max(best.end + 115, contextStart + 185));
    var snippet = best.text.slice(contextStart, contextEnd);
    if (contextStart > 0) snippet = "…" + snippet;
    if (contextEnd < best.text.length) snippet += "…";
    return snippet;
  }

  function foldWithMap(value) {
    var source = String(value == null ? "" : value);
    var normalized = "";
    var indexes = [];
    for (var index = 0; index < source.length; index += 1) {
      var folded = fold(source[index]);
      for (var foldedIndex = 0; foldedIndex < folded.length; foldedIndex += 1) {
        normalized += folded.charAt(foldedIndex);
        indexes.push(index);
      }
    }
    return { normalized: normalized, indexes: indexes };
  }

  function appendHighlighted(parent, text, terms) {
    var source = String(text == null ? "" : text);
    var projection = foldWithMap(source);
    var intervals = [];
    terms.forEach(function (term) {
      var offset = 0;
      while (offset < projection.normalized.length) {
        var match = projection.normalized.indexOf(term, offset);
        if (match === -1) break;
        var start = projection.indexes[match];
        var end = projection.indexes[match + Math.max(term.length - 1, 0)] + 1;
        intervals.push({ start: start, end: end });
        offset = match + Math.max(term.length, 1);
      }
    });
    intervals.sort(function (left, right) {
      return left.start - right.start || left.end - right.end;
    });
    var merged = [];
    intervals.forEach(function (interval) {
      var previous = merged[merged.length - 1];
      if (previous && interval.start <= previous.end) {
        previous.end = Math.max(previous.end, interval.end);
      } else {
        merged.push({ start: interval.start, end: interval.end });
      }
    });
    var cursor = 0;
    merged.forEach(function (interval) {
      if (interval.start > cursor) {
        parent.appendChild(document.createTextNode(source.slice(cursor, interval.start)));
      }
      var mark = document.createElement("mark");
      mark.textContent = source.slice(interval.start, interval.end);
      parent.appendChild(mark);
      cursor = interval.end;
    });
    if (cursor < source.length) {
      parent.appendChild(document.createTextNode(source.slice(cursor)));
    }
  }

  function addSearchController(input, list) {
    if (!input || !list) return null;
    var links = [];
    var activeIndex = -1;
    var resultIdPrefix = (input.id || "search") + "-result-";

    function setVisible(visible) {
      list.hidden = !visible;
      input.setAttribute("aria-expanded", visible ? "true" : "false");
      if (!visible) {
        input.removeAttribute("aria-activedescendant");
        activeIndex = -1;
      }
    }

    function setActive(index) {
      if (!links.length) return;
      activeIndex = (index + links.length) % links.length;
      links.forEach(function (link, linkIndex) {
        var active = linkIndex === activeIndex;
        link.classList.toggle("is-active", active);
        link.setAttribute("aria-selected", active ? "true" : "false");
      });
      input.setAttribute("aria-activedescendant", links[activeIndex].id);
      links[activeIndex].scrollIntoView({ block: "nearest" });
    }

    function addLink(title, url, snippet, tags, terms, index) {
      var item = document.createElement("li");
      item.setAttribute("role", "presentation");
      var link = document.createElement("a");
      link.className = "search-result";
      link.id = resultIdPrefix + index;
      link.href = rootPrefix + url;
      link.setAttribute("role", "option");
      link.setAttribute("aria-selected", "false");

      var titleElement = document.createElement("span");
      titleElement.className = "search-result-title";
      appendHighlighted(titleElement, title, terms);
      link.appendChild(titleElement);

      if (snippet) {
        var snippetElement = document.createElement("span");
        snippetElement.className = "search-result-snippet";
        appendHighlighted(snippetElement, snippet, terms);
        link.appendChild(snippetElement);
      }
      if (tags && tags.length) {
        var tagElement = document.createElement("span");
        tagElement.className = "search-result-tags";
        tagElement.textContent = tags
          .map(function (tag) {
            return String(tag).replace(/-/g, " ");
          })
          .join(" · ");
        link.appendChild(tagElement);
      }
      link.addEventListener("click", function () {
        window.setTimeout(highlightArrival, 0);
      });
      item.appendChild(link);
      list.appendChild(item);
      links.push(link);
    }

    function addHeading(label) {
      var item = document.createElement("li");
      item.className = "search-browse-heading";
      item.setAttribute("role", "presentation");
      item.textContent = label;
      list.appendChild(item);
    }

    function addMessage(label) {
      var item = document.createElement("li");
      item.className = "search-message";
      item.setAttribute("role", "presentation");
      item.textContent = label;
      list.appendChild(item);
    }

    function renderBrowse() {
      list.replaceChildren();
      links = [];
      activeIndex = -1;
      var index = 0;
      addHeading("Exams");
      exams.forEach(function (exam) {
        var count = Number(exam.question_count || 0);
        addLink(
          exam.title || exam.exam_id || "Exam",
          exam.url || "pages/exam-" + exam.exam_id + ".html",
          count + " " + (count === 1 ? "question" : "questions") +
            (exam.term ? " · " + exam.term : ""),
          [],
          [],
          index
        );
        index += 1;
      });
      if (!exams.length) addMessage("Exam pages are still being prepared.");

      addHeading("Topic guides");
      records
        .filter(function (record) {
          return record.type === "topic";
        })
        .forEach(function (topic) {
          addLink(
            topic.title || topic.id,
            topic.url,
            topic.snippet || "",
            [],
            [],
            index
          );
          index += 1;
        });

      var guideRecords = records.filter(function (record) {
        return record.type === "guide";
      });
      if (guideRecords.length) {
        addHeading("Guided walkthroughs");
        guideRecords.forEach(function (guide) {
          addLink(
            guide.title || guide.id,
            guide.url,
            guide.snippet || "",
            guide.tags || [],
            [],
            index
          );
          index += 1;
        });
      }

      var simulationRecords = records.filter(function (record) {
        return record.type === "simulation";
      });
      if (simulationRecords.length) {
        addHeading("Simulations");
        simulationRecords.forEach(function (simulation) {
          addLink(
            simulation.title || simulation.id,
            simulation.url,
            simulation.snippet || "",
            [],
            [],
            index
          );
          index += 1;
        });
      }

      var toolRecords = records.filter(function (record) {
        return record.type === "calculators" || record.type === "solvers";
      });
      if (toolRecords.length) {
        addHeading("Tools");
        toolRecords.forEach(function (tool) {
          addLink(
            tool.title || tool.id,
            tool.url,
            tool.snippet || "",
            [],
            [],
            index
          );
          index += 1;
        });
      }
    }

    function render(query) {
      var terms = termsFor(query);
      if (!terms.length) {
        renderBrowse();
        setVisible(true);
        return;
      }
      list.replaceChildren();
      links = [];
      activeIndex = -1;
      var matches = records.filter(function (record) {
        var haystack = recordText(record);
        return terms.every(function (term) {
          return haystack.indexOf(term) !== -1;
        });
      });
      if (!matches.length) {
        addMessage("No matches for “" + terms.join(" ") + "”.");
      } else {
        matches.slice(0, 50).forEach(function (record, index) {
          addLink(
            record.title || "Untitled",
            record.url || "",
            snippetFor(record, terms),
            record.tags || [],
            terms,
            index
          );
        });
      }
      setVisible(true);
    }

    input.addEventListener("input", function () {
      render(input.value);
    });
    input.addEventListener("focus", function () {
      render(input.value);
    });
    input.addEventListener("keydown", function (event) {
      if (event.key === "ArrowDown") {
        event.preventDefault();
        setActive(activeIndex + 1);
      } else if (event.key === "ArrowUp") {
        event.preventDefault();
        setActive(activeIndex - 1);
      } else if (event.key === "Enter") {
        event.preventDefault();
        var query = input.value.trim();
        if (query) {
          // rootPrefix contract: pages under website/pages/ (depth 1) reach
          // site-root assets with "../", while root-level pages (depth 0)
          // use no prefix. If page depth changes, keep searchUrl consistent.
          var isInPages = window.location.pathname.indexOf("/pages/") !== -1;
          var searchUrl = isInPages ? "../search.html" : "search.html";
          window.location.href = searchUrl + "?q=" + encodeURIComponent(query);
        }
      } else if (event.key === "Escape") {
        event.preventDefault();
        setVisible(false);
      }
    });
    document.addEventListener("click", function (event) {
      if (!event.target.closest(".search-box, .hero-search")) {
        setVisible(false);
      }
    });
    setVisible(false);
    return { input: input, render: render };
  }

  var siteController = addSearchController(
    document.getElementById("site-search"),
    document.getElementById("search-results")
  );
  addSearchController(
    document.getElementById("home-search"),
    document.getElementById("home-search-results")
  );

  document.addEventListener("keydown", function (event) {
    if (
      event.key !== "/" ||
      event.ctrlKey ||
      event.metaKey ||
      event.altKey ||
      event.target.matches("input, textarea, select, [contenteditable='true']")
    ) {
      return;
    }
    event.preventDefault();
    if (siteController) {
      siteController.input.focus();
      siteController.input.select();
      siteController.render(siteController.input.value);
    }
  });

  var themeButton = document.getElementById("theme-toggle");
  var themeStatus = document.getElementById("theme-status");
  var themeMedia = window.matchMedia
    ? window.matchMedia("(prefers-color-scheme: light)")
    : null;

  function storedTheme() {
    try {
      var saved = localStorage.getItem("dm-theme");
      return saved === "light" || saved === "dark" ? saved : null;
    } catch (_error) {
      return null;
    }
  }

  function preferredTheme() {
    return storedTheme() || (themeMedia && themeMedia.matches ? "light" : "dark");
  }

  function applyTheme(theme, persist) {
    if (theme !== "light" && theme !== "dark") return;
    document.documentElement.dataset.theme = theme;
    if (persist) {
      try {
        localStorage.setItem("dm-theme", theme);
      } catch (_error) {
        // The theme still works for this page when storage is unavailable.
      }
    }
    if (themeButton) {
      themeButton.setAttribute("aria-pressed", theme === "light" ? "true" : "false");
      themeButton.setAttribute(
        "aria-label",
        theme === "light" ? "Switch to dark theme" : "Switch to light theme"
      );
    }
    if (themeStatus) {
      themeStatus.textContent = "Current theme: " + theme + " theme";
    }
  }

  applyTheme(preferredTheme(), false);
  if (themeButton) {
    themeButton.addEventListener("click", function () {
      var current = document.documentElement.dataset.theme || preferredTheme();
      applyTheme(current === "dark" ? "light" : "dark", true);
    });
  }
  if (themeMedia) {
    var handleThemeChange = function () {
      if (!storedTheme()) {
        applyTheme(themeMedia.matches ? "light" : "dark", false);
      }
    };
    if (themeMedia.addEventListener) {
      themeMedia.addEventListener("change", handleThemeChange);
    } else if (themeMedia.addListener) {
      themeMedia.addListener(handleThemeChange);
    }
  }

  document.querySelectorAll('[data-action="toggle-solutions"]').forEach(function (button) {
    button.addEventListener("click", function () {
      var hidden = body.classList.toggle("solutions-hidden");
      button.setAttribute("aria-pressed", hidden ? "true" : "false");
      button.textContent = hidden ? "Show all solutions" : "Hide all solutions";
    });
  });

  document.querySelectorAll('[data-action="print-exam"]').forEach(function (button) {
    button.addEventListener("click", function () {
      body.dataset.printMode = "exam";
      window.print();
    });
  });
  document.querySelectorAll('[data-action="print-key"]').forEach(function (button) {
    button.addEventListener("click", function () {
      body.dataset.printMode = "key";
      window.print();
    });
  });
  window.addEventListener("afterprint", function () {
    delete body.dataset.printMode;
  });

  function highlightArrival() {
    if (!window.location.hash) return;
    var id = window.location.hash.slice(1);
    try {
      id = decodeURIComponent(id);
    } catch (_error) {
      // Keep the literal fragment when percent-decoding fails.
    }
    var target = document.getElementById(id);
    if (!target) return;
    target.classList.remove("arrival-highlight");
    void target.offsetWidth;
    target.classList.add("arrival-highlight");
    target.scrollIntoView({ block: "start" });
    window.setTimeout(function () {
      target.classList.remove("arrival-highlight");
    }, 1500);
  }

  window.addEventListener("hashchange", highlightArrival);
  if (window.location.hash) window.requestAnimationFrame(highlightArrival);

  /* ------------------------------------------------------------------ */
  /* KaTeX math rendering                                               */
  /* Loads KaTeX + auto-render from the CDN (unless the page head       */
  /* already loaded them) and typesets every math region in the body    */
  /* once the DOM is ready. Invalid fragments are left untouched so a   */
  /* render failure can never break the page.                           */
  /* ------------------------------------------------------------------ */

  var KATEX_CSS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css";
  var KATEX_JS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js";
  var AUTO_RENDER_JS =
    "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js";

  function loadScript(src) {
    return new Promise(function (resolve, reject) {
      var element = document.createElement("script");
      element.src = src;
      element.onload = resolve;
      element.onerror = reject;
      document.head.appendChild(element);
    });
  }

  function loadStylesheet(href) {
    if (document.querySelector('link[href="' + href + '"]')) {
      return Promise.resolve();
    }
    return new Promise(function (resolve, reject) {
      var element = document.createElement("link");
      element.rel = "stylesheet";
      element.href = href;
      element.onload = resolve;
      element.onerror = reject;
      document.head.appendChild(element);
    });
  }

  function renderMath() {
    if (
      typeof window.katex === "undefined" ||
      typeof window.renderMathInElement === "undefined"
    ) {
      return;
    }
    try {
      renderMathInElement(document.body, {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "\\[", right: "\\]", display: true },
          { left: "\\(", right: "\\)", display: false },
          { left: "$", right: "$", display: false },
        ],
        throwOnError: false,
      });
    } catch (_error) {
      // KaTeX is progressive enhancement: never break the page because of it.
    }
  }

  function initMath() {
    if (
      typeof window.katex !== "undefined" &&
      typeof window.renderMathInElement !== "undefined"
    ) {
      renderMath();
      return;
    }
    loadStylesheet(KATEX_CSS)
      .then(function () {
        return loadScript(KATEX_JS);
      })
      .then(function () {
        return loadScript(AUTO_RENDER_JS);
      })
      .then(renderMath, function () {
        // CDN unavailable: the build-time pre-rendered math stays visible.
      });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initMath);
  } else {
    initMath();
  }

(function () {
  "use strict";

  /* ------------------------------------------------------------------ */
  /* "Open in VS Code" buttons for Jupyter notebook links               */
  /* Works offline from file://: the absolute notebook path is derived  */
  /* from the page's own location at runtime (the site root is the      */
  /* parent of the website/ directory) and opened via vscode://file/.   */
  /* ------------------------------------------------------------------ */

  var VSCODE_SCHEME = "vscode://file/";
  var NOTEBOOK_SUFFIX = ".ipynb";
  var HINT_DELAY = 800;
  var HINT_MESSAGE = "vscode:// links only work when VS Code is installed";

  function repositoryRootUrl() {
    var pageUrl;
    try {
      pageUrl = new URL(location.href);
    } catch (_error) {
      return null;
    }
    try {
      var websiteDir = new URL(".", pageUrl);
      return new URL("..", websiteDir);
    } catch (_error) {
      return null;
    }
  }

  function resolveNotebookPath(href, rootUrl) {
    var target = String(href == null ? "" : href);
    if (!target) return null;
    if (target.charAt(0) === "/") {
      target = target.slice(1);
    }
    try {
      return new URL(target, rootUrl);
    } catch (_error) {
      return null;
    }
  }

  function createVscodeButton(accessibleName, notebookUrl) {
    var button = document.createElement("button");
    button.setAttribute("type", "button");
    button.className = "vscode-open";
    button.textContent = "Open in VS Code";
    button.setAttribute("aria-label", accessibleName);
    button.setAttribute("title", accessibleName);
    button.dataset.vscodeTarget = notebookUrl.pathname;
    button.addEventListener("click", function (event) {
      event.preventDefault();
      event.stopPropagation();
      navigateToVscode(notebookUrl, button);
    });
    return button;
  }

  function insertAfter(node, reference) {
    var parent = reference.parentNode;
    if (!parent) return;
    parent.insertBefore(node, reference.nextSibling);
  }

  var vscodeHintTimer = null;

  function removeVscodeHints() {
    if (vscodeHintTimer !== null) {
      window.clearTimeout(vscodeHintTimer);
      vscodeHintTimer = null;
    }
    document.querySelectorAll(".vscode-hint").forEach(function (hint) {
      if (hint.parentNode) hint.parentNode.removeChild(hint);
    });
  }

  function showVscodeHint(button) {
    removeVscodeHints();
    var hint = document.createElement("span");
    hint.className = "vscode-hint";
    hint.setAttribute("aria-live", "polite");
    hint.textContent = HINT_MESSAGE;
    insertAfter(hint, button);
    vscodeHintTimer = window.setTimeout(removeVscodeHints, 6000);
  }

  function navigateToVscode(notebookUrl, button) {
    var url = VSCODE_SCHEME + encodeURIComponent(notebookUrl.pathname);
    var leftPage = false;
    function onVisibilityChange() {
      if (document.visibilityState === "hidden") leftPage = true;
    }
    document.addEventListener("visibilitychange", onVisibilityChange);
    try {
      location.href = url;
    } catch (_error) {
      // The navigation could not be attempted; the hint below explains why.
    }
    window.setTimeout(function () {
      document.removeEventListener("visibilitychange", onVisibilityChange);
      if (!leftPage && document.visibilityState === "visible") {
        showVscodeHint(button);
      }
    }, HINT_DELAY);
  }

  function notebookNameFromAnchor(anchor, notebookUrl) {
    var name = String(anchor.textContent || "").trim();
    if (name) return name;
    var parts = notebookUrl.pathname.split("/");
    return parts[parts.length - 1] || notebookUrl.pathname;
  }

  function enhanceNotebookAnchor(anchor, pageUrl, rootUrl) {
    if (anchor.dataset.vscodeLinked) return;
    var href = anchor.getAttribute("href");
    var notebookUrl;
    if (href.charAt(0) === "/") {
      // Root-absolute style (/notebooks/x.ipynb), interpreted against the
      // repository root (the parent of the website/ directory).
      notebookUrl = resolveNotebookPath(href.slice(1), rootUrl);
    } else {
      // Page-relative style (../notebooks/x.ipynb), resolved from the page
      // URL itself as the brief requires.
      notebookUrl = resolveNotebookPath(href, pageUrl);
    }
    if (!notebookUrl) return;
    anchor.dataset.vscodeLinked = "true";
    var button = createVscodeButton(
      "Open " + notebookNameFromAnchor(anchor, notebookUrl) + " in VS Code",
      notebookUrl
    );
    insertAfter(button, anchor);
    anchor.addEventListener("click", function (event) {
      if (
        event.button !== 0 ||
        event.ctrlKey ||
        event.metaKey ||
        event.altKey ||
        event.shiftKey
      ) {
        return; // middle-click / modifier-click still opens the raw file
      }
      event.preventDefault();
      navigateToVscode(notebookUrl, button);
    });
  }

  function enhanceNotebookCode(code, rootUrl) {
    if (code.dataset.vscodeLinked) return;
    var text = String(code.textContent || "").trim();
    if (!text || text.slice(-NOTEBOOK_SUFFIX.length) !== NOTEBOOK_SUFFIX) return;
    var notebookUrl = resolveNotebookPath(text, rootUrl);
    if (!notebookUrl) return;
    code.dataset.vscodeLinked = "true";
    var button = createVscodeButton("Open " + text + " in VS Code", notebookUrl);
    insertAfter(button, code);
  }

  function initVscodeLinks() {
    var rootUrl = repositoryRootUrl();
    if (!rootUrl) return;
    var pageUrl;
    try {
      pageUrl = new URL(location.href);
    } catch (_error) {
      return;
    }
    document.querySelectorAll("a[href]").forEach(function (anchor) {
      var href = anchor.getAttribute("href") || "";
      if (href.slice(-NOTEBOOK_SUFFIX.length) === NOTEBOOK_SUFFIX) {
        enhanceNotebookAnchor(anchor, pageUrl, rootUrl);
      }
    });
    document.querySelectorAll("code").forEach(function (code) {
      enhanceNotebookCode(code, rootUrl);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initVscodeLinks);
  } else {
    initVscodeLinks();
  }
})();
})();
