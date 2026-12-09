/* 01017 Discrete Mathematics — dedicated search results page with content filters. */
(function () {
  "use strict";

  var body = document.body;
  var rootPrefix = body ? body.dataset.rootPrefix || "" : "";
  var queryInput = document.getElementById("search-query");
  var clearButton = document.getElementById("clear-search");
  var resultsList = document.getElementById("search-results-list");
  var noResults = document.getElementById("no-results");
  var resultCount = document.getElementById("result-count");
  var filterChips = document.querySelectorAll(".filter-chip");

  var records = Array.isArray(window.DISCRETE_MATH_SEARCH_INDEX)
    ? window.DISCRETE_MATH_SEARCH_INDEX
    : Array.isArray(window.DM_SEARCH_INDEX)
      ? window.DM_SEARCH_INDEX
      : [];

  function fold(value) {
    return String(value == null ? "" : value)
      .normalize("NFD")
      .replace(/[̀-ͯ]/g, "")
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

  function typeLabel(record) {
    var map = {
      question: "Exam question",
      topic: "Topic guide",
      guide: "Walkthrough",
      simulation: "Simulation",
      cheatsheet: "Cheatsheet",
      workthrough: "Workthrough",
      derivation: "Derivation",
      "formula-explorer": "Formula explorer",
    };
    return map[record.type] || record.type;
  }

  function typeTitle(record) {
    var map = {
      question: record.exam_title || "Exam",
      topic: record.title || record.id,
      guide: record.title || record.id,
      simulation: record.title || record.id,
      cheatsheet: record.title || record.id,
      workthrough: record.title || record.id,
      derivation: record.title || record.id,
      "formula-explorer": record.title || record.id,
    };
    return map[record.type] || record.title || record.id;
  }

  function recordUrl(record) {
    return rootPrefix + (record.url || "");
  }

  function escapeHtml(text) {
    var div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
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
    var html = "";
    var cursor = 0;
    merged.forEach(function (interval) {
      if (interval.start > cursor) {
        html += escapeHtml(source.slice(cursor, interval.start));
      }
      html += "<mark>" + escapeHtml(source.slice(interval.start, interval.end)) + "</mark>";
      cursor = interval.end;
    });
    if (cursor < source.length) {
      html += escapeHtml(source.slice(cursor));
    }
    parent.innerHTML = html;
  }

  function snippetFor(record, terms) {
    var best = null;
    // Look across title, snippet, and content fields for the best match window.
    var fields = [record.title || "", record.snippet || "", record.fields && record.fields.content ? record.fields.content : ""];
    fields.forEach(function (text) {
      if (!text) return;
      var projection = foldWithMap(text);
      var hits = 0;
      var firstStart = null;
      var firstEnd = null;
      terms.forEach(function (term) {
        var match = projection.normalized.indexOf(term);
        if (match === -1) return;
        hits += 1;
        var start = projection.indexes[match];
        var end = projection.indexes[match + Math.max(term.length - 1, 0)] + 1;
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
        best = { text: text, hits: hits, start: firstStart, end: firstEnd };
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

  function getActiveFilter() {
    for (var i = 0; i < filterChips.length; i += 1) {
      if (filterChips[i].classList.contains("active")) {
        return filterChips[i].getAttribute("data-type");
      }
    }
    return "all";
  }

  function setActiveFilter(type) {
    filterChips.forEach(function (chip) {
      if (chip.getAttribute("data-type") === type) {
        chip.classList.add("active");
        chip.setAttribute("aria-pressed", "true");
      } else {
        chip.classList.remove("active");
        chip.setAttribute("aria-pressed", "false");
      }
    });
  }

  function render() {
    var raw = queryInput ? queryInput.value : "";
    var terms = termsFor(raw);
    var filter = getActiveFilter();

    var matches = records.filter(function (record) {
      if (filter !== "all" && record.type !== filter) return false;
      if (!terms.length) return true;
      var haystack = recordText(record);
      return terms.every(function (term) {
        return haystack.indexOf(term) !== -1;
      });
    });

    resultCount.textContent =
      matches.length === 1
        ? "1 result"
        : matches.length + " results" + (terms.length ? " for “" + raw + "”" : "");

    resultsList.innerHTML = "";

    if (!matches.length) {
      if (noResults) noResults.classList.remove("hidden");
      resultsList.classList.add("hidden");
      return;
    }
    if (noResults) noResults.classList.add("hidden");
    resultsList.classList.remove("hidden");

    matches.forEach(function (record) {
      var item = document.createElement("li");
      item.setAttribute("role", "option");
      item.setAttribute("aria-selected", "false");

      var link = document.createElement("a");
      link.className = "search-result-page-link";
      link.href = recordUrl(record);

      // Type badge
      var badge = document.createElement("span");
      badge.className = "search-result-page-badge";
      badge.textContent = typeLabel(record);
      link.appendChild(badge);

      // Title
      var title = document.createElement("h3");
      title.className = "search-result-page-title";
      title.textContent = typeTitle(record);
      link.appendChild(title);

      // Snippet with highlights
      if (terms.length) {
        var snippet = document.createElement("p");
        snippet.className = "search-result-page-snippet";
        appendHighlighted(snippet, snippetFor(record, terms), terms);
        link.appendChild(snippet);
      } else if (record.snippet) {
        var snippet = document.createElement("p");
        snippet.className = "search-result-page-snippet";
        snippet.textContent = record.snippet;
        link.appendChild(snippet);
      }

      // Metadata line (exam, topics, etc.)
      var metaParts = [];
      if (record.exam_id) metaParts.push(record.exam_id.toUpperCase() + " · Q" + record.number);
      if (record.fields && record.fields.topics && record.fields.topics.length) {
        metaParts.push(record.fields.topics.join(" · "));
      }
      if (record.tags && record.tags.length && record.tags[0] !== "simulation") {
        metaParts.push(record.tags.join(" · "));
      }
      if (metaParts.length) {
        var meta = document.createElement("p");
        meta.className = "search-result-page-meta";
        meta.textContent = metaParts.join("  ·  ");
        link.appendChild(meta);
      }

      item.appendChild(link);
      resultsList.appendChild(item);
    });
  }

  function updateUrlQuery(value) {
    if (!history || !history.replaceState) return;
    var url = new URL(window.location.href);
    if (value) {
      url.searchParams.set("q", value);
    } else {
      url.searchParams.delete("q");
    }
    history.replaceState({}, "", url);
  }

  function init() {
    // Pre-fill query from URL ?q= parameter
    if (queryInput) {
      var params = new URLSearchParams(window.location.search);
      var q = params.get("q");
      if (q) {
        queryInput.value = q;
      }

      queryInput.addEventListener("input", function () {
        render();
        updateUrlQuery(queryInput.value);
      });
      queryInput.addEventListener("focus", render);
    }

    if (clearButton) {
      clearButton.addEventListener("click", function () {
        queryInput.value = "";
        render();
        updateUrlQuery("");
        queryInput.focus();
      });
    }

    filterChips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        setActiveFilter(chip.getAttribute("data-type"));
        render();
      });
    });

    setActiveFilter(getActiveFilter());
    render();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
