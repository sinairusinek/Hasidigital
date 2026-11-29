/**
 * Rebuild slide 6 of the Paris INALCO deck as NATIVE, EDITABLE Slides objects.
 *
 * Replaces the flat PNG (pipeline_roads.png) with real text boxes and lines,
 * so every label can be clicked and retyped in Google Slides.
 *
 * Layout mirrors robot/pipeline_roads.html: three lanes (Layout / Text /
 * Places & persons) crossing three road generations (cobbled track / paved
 * road / viaduct).
 *
 * Run buildSlide6() once. It deletes the PNG and the old bullet text box,
 * then draws the diagram. Safe to re-run: it clears the slide first.
 */

var DECK_ID = '1R4EkyZmexayknOsHDG1skEYvxympnf1eT5uaQfvQxb8';
var SLIDE_INDEX = 5; // zero-based: slide 6

// palette, matching the deck's warm cream house style
var INK    = '#17130E';
var BODY   = '#4A4034';
var MUTED  = '#9A8F7F';
var FAINT  = '#A2947F';
var GOLD   = '#B8863A';
var SUBTLE = '#6B5F4E';
var PAPER  = '#F3EDE1';
var COBBLE = '#C9BBA3';
var PAVED  = '#BFAF93';

var SERIF = 'Georgia';

// Slide is 720 x 405 pt (10in x 5.625in at 72pt/in) for a 16:9 deck.
// The HTML was 1600x900, so scale by 0.45.
function S(px) { return px * 0.45; }

function buildSlide6() {
  var deck = SlidesApp.openById(DECK_ID);
  var slide = deck.getSlides()[SLIDE_INDEX];

  // start clean
  slide.getPageElements().forEach(function (el) { el.remove(); });
  slide.getBackground().setSolidFill(PAPER);

  // ---------- heading ----------
  txt(slide, 'KICKER', S(72), S(40), S(600), S(26),
      '1 · GROWING UP ALONGSIDE AI', 8.5, GOLD, SERIF, false, SlidesApp.ParagraphAlignment.START);

  txt(slide, 'TITLE', S(68), S(60), S(900), S(50),
      'Our project grew up while AI did', 21, INK, SERIF, true, SlidesApp.ParagraphAlignment.START);

  txt(slide, 'SUB', S(70), S(126), S(1000), S(30),
      'Three steps of one pipeline, each driven down the same three generations of road.',
      10.5, SUBTLE, SERIF, false, SlidesApp.ParagraphAlignment.START, true);

  // ---------- era column headings ----------
  var eras = [
    { x: 295,  n: 'FIRST ROAD',  t: 'Hand work on a digital platform', d: 'the cobbled track' },
    { x: 650,  n: 'SECOND ROAD', t: 'Trained machine learning',        d: 'the paved road' },
    { x: 1015, n: 'THIRD ROAD',  t: 'LLMs and agents',                 d: 'the viaduct' }
  ];
  eras.forEach(function (e, i) {
    txt(slide, 'ERA_N' + i, S(e.x), S(182), S(340), S(20),
        e.n, 7.5, GOLD, SERIF, false, SlidesApp.ParagraphAlignment.CENTER);
    txt(slide, 'ERA_T' + i, S(e.x), S(202), S(340), S(40),
        e.t, 11, INK, SERIF, false, SlidesApp.ParagraphAlignment.CENTER);
    txt(slide, 'ERA_D' + i, S(e.x), S(243), S(340), S(20),
        e.d, 8, MUTED, SERIF, false, SlidesApp.ParagraphAlignment.CENTER, true);
  });

  // ---------- the three lanes ----------
  var lanes = [
    { y: 386, name: 'Layout',            sub: 'finding the lines',
      stops: [
        { tool: 'drawing zones by hand',   note: 'in Transkribus',                     now: false },
        { tool: 'trained layout models',   note: 'Transkribus, then Kraken',           now: false },
        { tool: 'an agent reads the page', note: 'region logic, reading order, flags',  now: true  }
      ] },
    { y: 556, name: 'Text',              sub: 'reading the print',
      stops: [
        { tool: 'typing the transcription', note: 'keyboard and proofreading',          now: false },
        { tool: 'HTR models',               note: 'Transkribus; Kraken fine-tuned',     now: true  },
        { tool: 'vision models',            note: 'tested, on par — not yet in production', now: false }
      ] },
    { y: 726, name: 'Places & persons',  sub: 'naming the world',
      stops: [
        { tool: 'reading and listing by hand', note: 'authority files',                 now: false },
        { tool: 'DictaBERT',                   note: 'Hebrew NER, morphology-aware',    now: false },
        { tool: 'LLM correction & linking',    note: 'spans fixed, gazetteer matched',  now: true  }
      ] }
  ];

  var stopX = [295, 638, 1005]; // left edge of each stop column

  lanes.forEach(function (ln, li) {
    // lane label, right-aligned against the start of the road
    txt(slide, 'LN' + li, S(60), S(ln.y - 28), S(218), S(28),
        ln.name, 12, INK, SERIF, false, SlidesApp.ParagraphAlignment.END);
    txt(slide, 'LS' + li, S(60), S(ln.y - 2), S(218), S(20),
        ln.sub, 7.5, MUTED, SERIF, false, SlidesApp.ParagraphAlignment.END, true);

    // road: three segments of growing solidity
    seg(slide, 292, ln.y, 612, ln.y, COBBLE, 1.1, SlidesApp.DashStyle.DOT);
    seg(slide, 612, ln.y, 975, ln.y, PAVED,  1.4, SlidesApp.DashStyle.DASH);
    var span = seg(slide, 975, ln.y, 1412, ln.y, GOLD, 1.7, SlidesApp.DashStyle.SOLID);
    span.setEndArrow(SlidesApp.ArrowStyle.FILL_ARROW);

    // piers under the viaduct
    [1060, 1160, 1260].forEach(function (px) {
      seg(slide, px, ln.y, px, ln.y + 20, '#DCCFB6', 0.9, SlidesApp.DashStyle.SOLID);
    });

    // the stop captions, sitting above the road
    ln.stops.forEach(function (st, si) {
      var top = st.now ? ln.y - 72 : ln.y - 66;
      txt(slide, 'T' + li + si, S(stopX[si]), S(top), S(300), S(30),
          st.tool, 10.25, st.now ? INK : BODY, SERIF, st.now,
          SlidesApp.ParagraphAlignment.CENTER);
      txt(slide, 'N' + li + si, S(stopX[si]), S(top + 28), S(300), S(26),
          st.note, 7.5, st.now ? '#8A7C68' : FAINT, SERIF, false,
          SlidesApp.ParagraphAlignment.CENTER);
    });
  });

  // ---------- closing line ----------
  var foot = slide.insertTextBox(
      'The old roads still carry traffic: Transkribus still does the HTR, DictaBERT still finds the names. ' +
      'Each new road was built over the last one — not instead of it.',
      S(70), S(806), S(1470), S(50));
  var ft = foot.getText();
  ft.getTextStyle().setFontFamily(SERIF).setFontSize(10.25)
    .setForegroundColor(SUBTLE).setItalic(true);
  // the claim itself upright and dark, so it reads as the point
  var claim = 'Transkribus still does the HTR, DictaBERT still finds the names.';
  var whole = ft.asString();
  var at = whole.indexOf(claim);
  if (at > -1) {
    ft.getRange(at, at + claim.length).getTextStyle()
      .setItalic(false).setBold(true).setForegroundColor('#2B251E');
  }
  foot.setContentAlignment(SlidesApp.ContentAlignment.TOP);

  // ---------- speaker notes ----------
  slide.getNotesPage().getSpeakerNotesShape().getText().setText(
    'The roads from the last slide, now with our own pipeline driving on them. ' +
    'Three steps — layout, text, places and persons — and each one has travelled the same ' +
    'three generations: hand work on a digital platform, trained machine learning, then LLMs ' +
    'and agents. The point is the bottom line: the old roads still carry the traffic. ' +
    'Transkribus still does our HTR; DictaBERT still finds the names. Each new road was built ' +
    'over the last one, not instead of it. Note the one lane that has NOT crossed over: for ' +
    'text, the viaduct is built but we are not driving on it — we tested a Hebrew vision model ' +
    '(Qwen3-VL fine-tune, CER 3.0% against Transkribus’s 3.2%), on par but not yet in production.');

  return 'slide 6 rebuilt as native text';
}

/** A transparent, unpadded text box. */
function txt(slide, name, x, y, w, h, s, size, color, font, bold, align, italic) {
  var box = slide.insertTextBox(s, x, y, w, h);
  var t = box.getText();
  t.getTextStyle()
    .setFontFamily(font).setFontSize(size)
    .setForegroundColor(color).setBold(!!bold).setItalic(!!italic);
  t.getParagraphs().forEach(function (p) {
    p.getRange().getParagraphStyle().setParagraphAlignment(align);
  });
  box.setContentAlignment(SlidesApp.ContentAlignment.TOP);
  return box;
}

/** A line segment in slide points. */
function seg(slide, x1, y1, x2, y2, color, weight, dash) {
  var l = slide.insertLine(SlidesApp.LineCategory.STRAIGHT,
                           S(x1), S(y1), S(x2), S(y2));
  l.getLineFill().setSolidFill(color);
  l.setWeight(weight);
  l.setDashStyle(dash);
  return l;
}
