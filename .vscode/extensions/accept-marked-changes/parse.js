// Finds changes written as
//   (YYY) *old* **new**   replacement   -> new
//   (YYY) **new**         insertion     -> new
//   (YYY) *old*           deletion      -> (nothing)
//   (YYY) new text        plain marker  -> new text
const MARKER = "(YYY)";

const isSpace = (char) => char === undefined || /\s/.test(char);

// Index after inline math or a code span that starts at `pos`, or `pos` if there is none.
function skipVerbatim(text, pos, limit) {
  if (text[pos] === "`") {
    const ticks = /^`+/.exec(text.slice(pos, limit))[0];
    const end = text.indexOf(ticks, pos + ticks.length);
    return end >= 0 && end + ticks.length <= limit ? end + ticks.length : pos + ticks.length;
  }
  if (text[pos] === "$") {
    if (text[pos + 1] === "$") {
      const end = text.indexOf("$$", pos + 2);
      return end >= 0 && end + 2 <= limit ? end + 2 : pos + 2;
    }
    // Pandoc's rule, so that an amount like $5 is not taken for math.
    if (isSpace(text[pos + 1])) return pos;
    for (let i = pos + 1; i < limit; i++) {
      if (text[i] === "\\") i++;
      else if (text[i] === "$" && !isSpace(text[i - 1]) && !/\d/.test(text[i + 1] ?? "")) return i + 1;
    }
  }
  return pos;
}

// Reads *...* (width 1) or **...** (width 2) at `start`. Returns null if it is not closed.
function readEmphasis(text, start, width, limit) {
  const contentStart = start + width;
  if (isSpace(text[contentStart])) return null;
  const nested = []; // widths of the open emphasis inside
  let pos = contentStart;
  while (pos < limit) {
    if (text[pos] === "\\") {
      pos += 2;
      continue;
    }
    const next = skipVerbatim(text, pos, limit);
    if (next > pos) {
      pos = next;
      continue;
    }
    if (text[pos] !== "*") {
      pos++;
      continue;
    }
    let run = 1;
    while (text[pos + run] === "*") run++;
    const canOpen = !isSpace(text[pos + run]);
    const canClose = !isSpace(text[pos - 1]);
    while (run > 0) {
      const inner = nested[nested.length - 1];
      if (canClose && inner !== undefined && run >= inner) {
        nested.pop();
        pos += inner;
        run -= inner;
      } else if (canClose && inner === undefined && run >= width) {
        return { text: text.slice(contentStart, pos), end: pos + width };
      } else if (canOpen) {
        const opened = run >= 2 ? 2 : 1;
        nested.push(opened);
        pos += opened;
        run -= opened;
      } else {
        pos += run;
        run = 0;
      }
    }
  }
  return null;
}

const skipBlanks = (text, pos) => pos + /^[ \t]*/.exec(text.slice(pos))[0].length;

// Each change: text.slice(start, end) is replaced by `replacement`. The cursor belongs to
// the change if it is between `start` and `reach`.
function findChanges(text) {
  const changes = [];
  let start = text.indexOf(MARKER);
  while (start >= 0) {
    const afterMarker = start + MARKER.length;
    const nextMarker = text.indexOf(MARKER, afterMarker);
    const rest = text.slice(afterMarker);
    const blankLine = rest.search(/\r?\n[ \t]*\r?\n/);
    const limit = Math.min(
      blankLine < 0 ? text.length : afterMarker + blankLine,
      nextMarker < 0 ? text.length : nextMarker
    );

    const body = skipBlanks(text, afterMarker);
    let change = { start, end: body, replacement: "", kind: "marker" };
    if (text.startsWith("**", body)) {
      const added = readEmphasis(text, body, 2, limit);
      if (added) change = { start, end: added.end, replacement: added.text, kind: "insertion" };
    } else if (text[body] === "*") {
      const removed = readEmphasis(text, body, 1, limit);
      if (removed) {
        // The new text may start on the next line.
        const gap = /^[ \t]*(?:\r?\n[ \t]*)?/.exec(text.slice(removed.end))[0].length;
        const added = text.startsWith("**", removed.end + gap)
          ? readEmphasis(text, removed.end + gap, 2, limit)
          : null;
        if (added) {
          change = { start, end: added.end, replacement: added.text, kind: "replacement" };
        } else {
          // Do not leave two spaces where the old text was.
          const end = isSpace(text[start - 1]) ? skipBlanks(text, removed.end) : removed.end;
          change = { start, end, replacement: "", kind: "deletion" };
        }
      }
    }

    change.reach = change.end;
    if (change.kind === "marker") {
      const lineEnd = /\r?\n|$/.exec(text.slice(body)).index + body;
      change.reach = Math.max(change.end, Math.min(lineEnd, nextMarker < 0 ? lineEnd : nextMarker - 1));
    }
    changes.push(change);
    start = nextMarker;
  }
  return changes;
}

function applyChanges(text, changes) {
  return [...changes]
    .sort((a, b) => b.start - a.start)
    .reduce((result, c) => result.slice(0, c.start) + c.replacement + result.slice(c.end), text);
}

module.exports = { findChanges, applyChanges };
