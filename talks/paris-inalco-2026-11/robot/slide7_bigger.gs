/**
 * SLIDE 7 (the pipeline-roads diagram) — REBUILD AT AUDITORIUM SIZE.
 *
 * Why a rebuild rather than just a font bump: slide6_native.gs set the stop
 * notes at 7.5pt, the era kickers at 7.5pt and the lane subtitles at 7.5pt,
 * inside caption boxes 346px wide, with the three lanes 185px apart. Simply
 * scaling the type up makes most captions wrap, and a wrapped caption in a
 * one-line slot runs into the road drawn below it. So the geometry has to
 * give the text the room: wider stop columns, a wider lane-label gutter,
 * more air between the lanes.
 *
 * Sizes, before -> after (pt):
 *   kicker            8.5  -> 12
 *   title            21    -> 27
 *   subtitle         10.5  -> 14
 *   era kicker        7.5  -> 10.5
 *   era title        10.5  -> 13
 *   era descriptor    8    -> 11
 *   lane name        11.5  -> 14
 *   lane subtitle     7.5  -> 10.5
 *   stop tool        10    -> 14
 *   stop note         7.5  -> 10.5
 *   footer           10.25 -> 13
 *
 * NO WORDING IS CHANGED. Every string below is identical to the one in
 * slide6_native.gs, speaker notes included; only sizes and positions differ.
 * The layout was checked by rendering it at 1600x900 before it was written
 * here: nothing wraps and nothing overlaps.
 *
 * The chapbook frame rules from styling/frames.gs are not redrawn here --
 * re-run addFrames() afterwards to put them back on this slide.
 *
 * Finds the slide BY CONTENT, not by index: earlier scripts referred to the
 * roads slide as both index 5 and index 6.
 *
 * Run: rebuildSlide7Big()
 */

var B_DECK_ID = '1R4EkyZmexayknOsHDG1skEYvxympnf1eT5uaQfvQxb8';

var INK    = '#17130E';
var BODY   = '#4A4034';
var MUTED  = '#9A8F7F';
var FAINT  = '#A2947F';
var GOLD   = '#B8863A';
var SUBTLE = '#6B5F4E';
var PAPER  = '#F3EDE1';
var COBBLE = '#C9BBA3';
var PAVED  = '#BFAF93';
var SERIF  = 'Georgia';

// 1600 x 900 design space -> 720 x 405 pt slide
function S(px) { return px * 0.45; }

// verified geometry
var COL_W = 432;
var STOPX = [238, 630, 1022];
var GUT   = 246;          // lane-label gutter
var RD0   = 258, RD1 = 1434;   // road span

/** Identify the roads slide by its own text. */
function isRoadsSlide(slide) {
  var hit = 0;
  slide.getPageElements().forEach(function (el) {
    if (el.getPageElementType().toString() !== 'SHAPE') return;
    var s = '';
    try { s = el.asShape().getText().asString(); } catch (e) { return; }
    if (/Places & persons|the cobbled track|the viaduct|old roads still carry/.test(s)) hit++;
  });
  return hit >= 2;
}

function findRoadsSlide(deck) {
  var found = null, idx = -1;
  deck.getSlides().forEach(function (s, i) {
    if (!found && isRoadsSlide(s)) { found = s; idx = i; }
  });
  if (!found) throw new Error('Could not find the roads slide by its text. Nothing was changed.');
  Logger.log('roads slide found at index ' + idx + ' (slide ' + (idx + 1) + ')');
  return found;
}

function rebuildSlide7Big() {
  var deck = SlidesApp.openById(B_DECK_ID);
  var slide = findRoadsSlide(deck);

  slide.getPageElements().forEach(function (el) { el.remove(); });
  slide.getBackground().setSolidFill(PAPER);

  // ---------- heading ----------
  txt(slide, S(68), S(28), S(1000), S(26),
      '1 · GROWING UP ALONGSIDE AI', 12, GOLD, SERIF, false, 'START');

  txt(slide, S(66), S(48), S(1480), S(54),
      'Our project grew up while AI did', 27, INK, SERIF, true, 'START');

  txt(slide, S(68), S(110), S(1480), S(32),
      'Three steps of one pipeline, each driven down the same three generations of road.',
      14, SUBTLE, SERIF, false, 'START', true);

  // ---------- era column headings ----------
  var eras = [
    { n: 'FIRST ROAD',  t: 'Hand work on a digital platform', d: 'the cobbled track' },
    { n: 'SECOND ROAD', t: 'Trained machine learning',        d: 'the paved road' },
    { n: 'THIRD ROAD',  t: 'LLMs and agents',                 d: 'the viaduct' }
  ];
  eras.forEach(function (e, i) {
    txt(slide, S(STOPX[i]), S(170), S(COL_W), S(22),
        e.n, 10.5, GOLD, SERIF, false, 'CENTER');
    txt(slide, S(STOPX[i]), S(192), S(COL_W), S(30),
        e.t, 13, INK, SERIF, false, 'CENTER');
    txt(slide, S(STOPX[i]), S(226), S(COL_W), S(24),
        e.d, 11, MUTED, SERIF, false, 'CENTER', true);
  });

  // ---------- the three lanes ----------
  var lanes = [
    { y: 430, name: 'Layout',           sub: 'finding the lines',
      stops: [
        { tool: 'drawing zones by hand',   note: 'in Transkribus',                        now: false },
        { tool: 'trained layout models',   note: 'Transkribus, then Kraken',              now: false },
        { tool: 'an agent reads the page', note: 'region logic, reading order, flags',    now: true  }
      ] },
    { y: 614, name: 'Text',             sub: 'reading the print',
      stops: [
        { tool: 'typing the transcription', note: 'keyboard and proofreading',            now: false },
        { tool: 'HTR models',               note: 'Transkribus; Kraken fine-tuned',       now: true  },
        { tool: 'vision models',            note: 'tested, on par — not yet in production', now: false }
      ] },
    { y: 798, name: 'Places & persons', sub: 'naming the world',
      stops: [
        { tool: 'reading and listing by hand', note: 'authority files',                   now: false },
        { tool: 'DictaBERT',                   note: 'Hebrew NER, morphology-aware',      now: false },
        { tool: 'LLM correction & linking',    note: 'spans fixed, gazetteer matched',    now: true  }
      ] }
  ];

  lanes.forEach(function (ln) {
    // lane label, right-aligned into the gutter
    txt(slide, S(0), S(ln.y - 54), S(GUT), S(32),
        ln.name, 14, INK, SERIF, false, 'END');
    txt(slide, S(0), S(ln.y - 22), S(GUT), S(22),
        ln.sub, 10.5, MUTED, SERIF, false, 'END', true);

    // road: three segments of growing solidity
    seg(slide, RD0, ln.y, 600, ln.y, COBBLE, 1.3, SlidesApp.DashStyle.DOT);
    seg(slide, 600, ln.y, 972, ln.y, PAVED,  1.6, SlidesApp.DashStyle.DASH);
    var span = seg(slide, 972, ln.y, RD1, ln.y, GOLD, 2.0, SlidesApp.DashStyle.SOLID);
    span.setEndArrow(SlidesApp.ArrowStyle.FILL_ARROW);

    // piers under the viaduct
    [1060, 1170, 1280].forEach(function (px) {
      seg(slide, px, ln.y, px, ln.y + 22, '#DCCFB6', 1.0, SlidesApp.DashStyle.SOLID);
    });

    // the stop captions, sitting above the road
    ln.stops.forEach(function (st, si) {
      var top = ln.y - 122;
      txt(slide, S(STOPX[si]), S(top), S(COL_W), S(30),
          st.tool, 14, st.now ? INK : BODY, SERIF, st.now, 'CENTER');
      txt(slide, S(STOPX[si]), S(top + 34), S(COL_W), S(52),
          st.note, 10.5, st.now ? '#8A7C68' : FAINT, SERIF, false, 'CENTER');
    });
  });

  // ---------- closing line ----------
  var foot = slide.insertTextBox(
      'The old roads still carry traffic: Transkribus still does the HTR, DictaBERT still finds the names. ' +
      'Each new road was built over the last one — not instead of it.',
      S(68), S(832), S(1470), S(58));
  var ft = foot.getText();
  ft.getTextStyle().setFontFamily(SERIF).setFontSize(13)
    .setForegroundColor(SUBTLE).setItalic(true);
  var claim = 'Transkribus still does the HTR, DictaBERT still finds the names.';
  var whole = ft.asString();
  var at = whole.indexOf(claim);
  if (at > -1) {
    ft.getRange(at, at + claim.length).getTextStyle()
      .setItalic(false).setBold(true).setForegroundColor('#2B251E');
  }
  foot.setContentAlignment(SlidesApp.ContentAlignment.TOP);

  // ---------- speaker notes (wording unchanged) ----------
  slide.getNotesPage().getSpeakerNotesShape().getText().setText(
    'The roads from the last slide, now with our own pipeline driving on them. ' +
    'Three steps — layout, text, places and persons — and each one has travelled the same ' +
    'three generations: hand work on a digital platform, trained machine learning, then LLMs ' +
    'and agents. The point is the bottom line: the old roads still carry the traffic. ' +
    'Transkribus still does our HTR; DictaBERT still finds the names. Each new road was built ' +
    'over the last one, not instead of it. Note the one lane that has NOT crossed over: for ' +
    'text, the viaduct is built but we are not driving on it — we tested a Hebrew vision model ' +
    '(Qwen3-VL fine-tune, CER 3.0% against Transkribus’s 3.2%), on par but not yet in production.');

  return 'slide 7 rebuilt at auditorium size';
}

/** A transparent, unpadded text box. */
function txt(slide, x, y, w, h, s, size, color, font, bold, align, italic) {
  var box = slide.insertTextBox(s, x, y, w, h);
  var t = box.getText();
  t.getTextStyle()
    .setFontFamily(font).setFontSize(size)
    .setForegroundColor(color).setBold(!!bold).setItalic(!!italic);
  var a = SlidesApp.ParagraphAlignment[align];
  t.getParagraphs().forEach(function (p) {
    p.getRange().getParagraphStyle().setParagraphAlignment(a);
  });
  box.setContentAlignment(SlidesApp.ContentAlignment.TOP);
  return box;
}

/** A line segment, in design-space px. */
function seg(slide, x1, y1, x2, y2, color, weight, dash) {
  var l = slide.insertLine(SlidesApp.LineCategory.STRAIGHT,
                           S(x1), S(y1), S(x2), S(y2));
  l.getLineFill().setSolidFill(color);
  l.setWeight(weight);
  l.setDashStyle(dash);
  return l;
}
