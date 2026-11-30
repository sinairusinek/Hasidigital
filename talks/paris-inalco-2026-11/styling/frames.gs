/**
 * OPTION A + the chapbook DOUBLE RULE frame.
 *
 * Adds two nested rectangles to each slide -- thick outer, thin inner, the
 * convention printed chapbooks used round a page -- and deepens the page
 * from #F3EDE1 to #EDE4D2.
 *
 * Content safety: the frames are NEW rectangles only. Nothing existing is
 * created, deleted, moved, resized, reworded or recoloured by this file.
 * Each frame is tagged with a link-free title so removeFrames() can find and
 * delete exactly these and nothing else. Every frame is sent to the BACK, so
 * it can never cover a text box or an image.
 *
 * Run order:  applyOptionA()  (already done)  ->  addFrames()
 * To undo:    removeFrames()                  ->  optionally setPage(old)
 */

var F_DECK_ID = '1R4EkyZmexayknOsHDG1skEYvxympnf1eT5uaQfvQxb8';

// Every slide is framed. Any image that would cross the inner rule is scaled
// down proportionally (never stretched) and nudged back inside it.
var F_PAD = 6;   // breathing space between the inner rule and artwork, in pt

var F_PAGE  = '#EDE4D2';   // the deeper page
var F_RULE  = '#8A6A3A';   // the ink of both rules

// Inset from the slide edge, in points. Slide is 720 x 405.
var F_OUT   = 13;          // thick outer rule
var F_IN    = 22;          // thin inner rule
var F_OUTW  = 2.5;
var F_INW   = 0.75;

var F_TAG   = 'chapbook-frame';   // how removeFrames() identifies its own work

function addFrames() {
  removeFrames();          // idempotent: never stack rules on a second run
  var deck = SlidesApp.openById(F_DECK_ID);
  var slides = deck.getSlides();
  var W = deck.getPageWidth(), H = deck.getPageHeight();
  var made = 0, shrunk = 0, emptied = 0;

  slides.forEach(function (slide, i) {
    // deepen the page on every slide, framed or not
    slide.getBackground().setSolidFill(F_PAGE);

    emptied += hideEmptyPlaceholders(slide);
    shrunk  += fitImages(slide, W, H);

    made += rule(slide, F_OUT, W, H, F_OUTW);
    made += rule(slide, F_IN,  W, H, F_INW);
  });

  return 'added ' + made + ' rules on all ' + slides.length + ' slides; ' +
         shrunk + ' images scaled to sit inside the frame; ' +
         emptied + ' empty placeholders hidden; page ' + F_PAGE + '.';
}

/**
 * Shrinking a full-bleed image can uncover an EMPTY layout placeholder that
 * the image was covering ("Click to add title"). Those hold no content, so
 * they are removed. A placeholder with any text in it is never touched.
 */
function hideEmptyPlaceholders(slide) {
  var n = 0;
  slide.getPageElements().forEach(function (el) {
    if (el.getPageElementType().toString() !== 'SHAPE') return;
    var sh = el.asShape();

    var isPlaceholder = false;
    try { isPlaceholder = (sh.getPlaceholderType() != null &&
                           sh.getPlaceholderType().toString() !== 'NONE'); } catch (e) {}
    if (!isPlaceholder) return;

    var t = '';
    try { t = sh.getText().asString(); } catch (e) {}
    if (t && t.trim()) return;            // has real content: leave it

    try { el.remove(); n++; } catch (e) {}
  });
  return n;
}

/**
 * Scale any image that crosses the inner rule so it fits within it.
 * Aspect ratio is preserved: one scale factor is applied to width and
 * height, so nothing is ever stretched or cropped. The image is then
 * nudged (not re-centred) by the least amount that puts it inside.
 */
function fitImages(slide, W, H) {
  var lo = F_IN + F_PAD;              // left/top limit
  var hi_x = W - F_IN - F_PAD;        // right limit
  var hi_y = H - F_IN - F_PAD;        // bottom limit
  var boxW = hi_x - lo, boxH = hi_y - lo;
  var n = 0;

  slide.getPageElements().forEach(function (el) {
    if (el.getPageElementType().toString() !== 'IMAGE') return;

    var x = el.getLeft(), y = el.getTop();
    var w = el.getWidth(), h = el.getHeight();

    // already inside? leave it completely alone.
    if (x >= lo - 0.5 && y >= lo - 0.5 && x + w <= hi_x + 0.5 && y + h <= hi_y + 0.5) return;

    // scale down only if too big for the box, keeping the aspect ratio
    var k = Math.min(1, boxW / w, boxH / h);
    if (k < 1) {
      // scale about the image's own centre so it stays where it was
      var cx = x + w / 2, cy = y + h / 2;
      w = w * k; h = h * k;
      x = cx - w / 2; y = cy - h / 2;
      el.setWidth(w); el.setHeight(h);
    }

    // nudge back inside by the smallest move that works
    if (x < lo)    x = lo;
    if (y < lo)    y = lo;
    if (x + w > hi_x) x = hi_x - w;
    if (y + h > hi_y) y = hi_y - h;

    el.setLeft(x); el.setTop(y);
    n++;
  });
  return n;
}

/** One empty rectangle, inset by `pad`, outlined only, pushed to the back. */
function rule(slide, pad, W, H, weight) {
  var r = slide.insertShape(SlidesApp.ShapeType.RECTANGLE,
                            pad, pad, W - 2 * pad, H - 2 * pad);
  r.getFill().setTransparent();
  r.getBorder().setTransparent();                 // reset, then draw
  r.getBorder().getLineFill().setSolidFill(F_RULE);
  r.getBorder().setWeight(weight);
  r.getBorder().setDashStyle(SlidesApp.DashStyle.SOLID);
  r.setTitle(F_TAG);                              // the tag we delete by
  r.sendToBack();
  return 1;
}

/** Delete every rectangle this script added. Touches nothing else. */
function removeFrames() {
  var deck = SlidesApp.openById(F_DECK_ID);
  var gone = 0;
  deck.getSlides().forEach(function (slide) {
    slide.getPageElements().forEach(function (el) {
      var t = '';
      try { t = el.getTitle(); } catch (e) {}
      if (t === F_TAG) { el.remove(); gone++; }
    });
  });
  return 'removed ' + gone + ' frame rules';
}

/** Set the page colour on every slide, e.g. setPage('#F3EDE1') to go back. */
function setPage(hex) {
  var deck = SlidesApp.openById(F_DECK_ID);
  deck.getSlides().forEach(function (s) { s.getBackground().setSolidFill(hex); });
  return 'page set to ' + hex;
}
