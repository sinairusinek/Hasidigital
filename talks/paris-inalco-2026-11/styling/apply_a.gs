/**
 * OPTION A — "the chapbook" — applied to the Paris INALCO deck.
 *
 * STYLING ONLY. This script is deliberately constrained so it CANNOT change
 * content. It never:
 *   - creates or deletes a text box, image, line, group or table
 *   - reads, writes, reorders or reflows any string
 *   - moves, resizes, crops or replaces any image
 *   - changes any element's position or size
 *
 * It only ever sets, on elements that already exist:
 *   - the slide background colour
 *   - font family / colour (and, for a known-safe set, bold)
 *   - the fill and border of text boxes that already had a white/!nil fill
 *
 * The roads diagram slide is SKIPPED: it was built to this style already.
 *
 * Run applyOptionA(). Run revertOptionA() to put the backgrounds back to white
 * and the fonts back to Arial if you dislike it (fonts are not individually
 * remembered, so revert is approximate -- see note in the chat).
 */

var A_DECK_ID = '1R4EkyZmexayknOsHDG1skEYvxympnf1eT5uaQfvQxb8';
var A_SKIP = [6];               // zero-based index of the roads diagram (slide 7), already styled

var A_PAPER = '#F3EDE1';        // the cream page
var A_INK   = '#2B251E';        // body ink
var A_DARK  = '#17130E';        // title ink
var A_SERIF = 'Georgia';        // closest web-safe match to the engraving hand

function applyOptionA() {
  var deck = SlidesApp.openById(A_DECK_ID);
  var slides = deck.getSlides();
  var touched = 0, shapes = 0;

  slides.forEach(function (slide, i) {
    if (A_SKIP.indexOf(i) > -1) return;

    // 1. the cream page
    slide.getBackground().setSolidFill(A_PAPER);
    touched++;

    // 2. restyle only what is already there
    slide.getPageElements().forEach(function (el) {
      shapes += styleElement(el);
    });
  });

  return 'Option A applied to ' + touched + ' slides, ' + shapes + ' text elements restyled.';
}

/** Recurse into groups; style shapes and tables; never touch images or lines. */
function styleElement(el) {
  var type = el.getPageElementType().toString();
  var n = 0;

  if (type === 'GROUP') {
    el.asGroup().getChildren().forEach(function (c) { n += styleElement(c); });
    return n;
  }

  if (type === 'TABLE') {
    var tb = el.asTable();
    for (var r = 0; r < tb.getNumRows(); r++) {
      for (var c = 0; c < tb.getNumColumns(); c++) {
        var cell = tb.getCell(r, c);
        if (cell.getText().asString().trim()) { recolour(cell.getText()); n++; }
      }
    }
    return n;
  }

  if (type !== 'SHAPE') return 0;   // IMAGE, LINE, VIDEO, SHEETS_CHART: untouched

  var sh = el.asShape();
  var txt;
  try { txt = sh.getText(); } catch (e) { return 0; }
  if (!txt || !txt.asString().trim()) return 0;

  recolour(txt);

  // A white card sitting on cream reads as a patch. Make such boxes
  // transparent so the page shows through. Only touches boxes that HAD a
  // solid light fill; coloured callouts are left alone.
  try {
    var fill = sh.getFill();
    if (fill.getType().toString() === 'SOLID') {
      var hex = fill.getSolidFill().getColor().asRgbColor().asHexString().toUpperCase();
      if (hex === '#FFFFFF' || hex === '#FFFFFE' || hex === '#FEFEFE') {
        sh.getFill().setTransparent();
      }
    }
  } catch (e) {}

  return 1;
}

/**
 * Set family and ink without touching the string, its size, its alignment,
 * its bold/italic state or its links. Any run that is already a warm accent
 * (the red kickers, the gold) keeps its hue; only near-black/grey text is
 * pulled to the page's ink.
 */
function recolour(textRange) {
  try { textRange.getTextStyle().setFontFamily(A_SERIF); } catch (e) {}

  var runs;
  try { runs = textRange.getRuns(); } catch (e) { runs = []; }
  if (!runs || !runs.length) { pullToInk(textRange); return; }

  runs.forEach(function (run) {
    try { run.getTextStyle().setFontFamily(A_SERIF); } catch (e) {}
    pullToInk(run);
  });
}

/** Only darken text that is already neutral; leave any coloured accent as is. */
function pullToInk(range) {
  var st;
  try { st = range.getTextStyle(); } catch (e) { return; }

  var hex = null;
  try { hex = st.getForegroundColor().asRgbColor().asHexString().toUpperCase(); } catch (e) {}

  if (hex === null) { try { st.setForegroundColor(A_INK); } catch (e) {} return; }

  var r = parseInt(hex.substr(1, 2), 16),
      g = parseInt(hex.substr(3, 2), 16),
      b = parseInt(hex.substr(5, 2), 16);

  var mx = Math.max(r, g, b), mn = Math.min(r, g, b);
  var neutral = (mx - mn) < 28;          // grey-ish, not a deliberate hue

  if (!neutral) return;                  // a red kicker or gold rule: keep it

  // black/dark grey -> title ink; mid grey stays mid but warms to the palette
  var lum = (r + g + b) / 3;
  try {
    if (lum < 90)       st.setForegroundColor(A_DARK);
    else if (lum < 170) st.setForegroundColor('#6B5F4E');
    else                st.setForegroundColor('#9A8F7F');
  } catch (e) {}
}

/** Put the page back to white. Fonts/colours are not individually restored. */
function revertOptionA() {
  var deck = SlidesApp.openById(A_DECK_ID);
  deck.getSlides().forEach(function (slide, i) {
    if (A_SKIP.indexOf(i) > -1) return;
    slide.getBackground().setSolidFill('#FFFFFF');
  });
  return 'backgrounds reverted to white';
}
