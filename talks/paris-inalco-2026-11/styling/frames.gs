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

// A slide counts as full-bleed -- and so gets no frame -- when a single image
// covers this much of the page. Measured, not guessed, so the list cannot be
// wrong the way a hand-written one can.
var F_BLEED_COVER = 0.55;

var F_PAGE  = '#EDE4D2';   // the deeper page
var F_RULE  = '#8A6A3A';   // the ink of both rules

// Inset from the slide edge, in points. Slide is 720 x 405.
var F_OUT   = 13;          // thick outer rule
var F_IN    = 22;          // thin inner rule
var F_OUTW  = 2.5;
var F_INW   = 0.75;

var F_TAG   = 'chapbook-frame';   // how removeFrames() identifies its own work

function addFrames() {
  var deck = SlidesApp.openById(F_DECK_ID);
  var slides = deck.getSlides();
  var W = deck.getPageWidth(), H = deck.getPageHeight();
  var made = 0, skipped = 0;

  slides.forEach(function (slide, i) {
    // deepen the page on every slide, framed or not
    slide.getBackground().setSolidFill(F_PAGE);

    if (isBleed(slide, W, H)) { skipped++; return; }   // leave artwork alone

    made += rule(slide, F_OUT, W, H, F_OUTW);
    made += rule(slide, F_IN,  W, H, F_INW);
  });

  return 'added ' + made + ' rules on ' + (slides.length - skipped) +
         ' slides (' + skipped + ' full-bleed slides left unframed); page ' +
         F_PAGE + ' on all ' + slides.length + '.';
}

/** True when one image covers most of the slide. */
function isBleed(slide, W, H) {
  var page = W * H, biggest = 0;
  slide.getPageElements().forEach(function (el) {
    if (el.getPageElementType().toString() !== 'IMAGE') return;
    var a = el.getWidth() * el.getHeight();
    if (a > biggest) biggest = a;
  });
  return (biggest / page) >= F_BLEED_COVER;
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
