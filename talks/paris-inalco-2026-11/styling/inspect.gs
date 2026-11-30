/**
 * READ-ONLY inventory of the Paris INALCO deck.
 * Changes nothing. Prints every page element so the restyle can be planned
 * against what is actually there.
 */
var DECK_ID = '1R4EkyZmexayknOsHDG1skEYvxympnf1eT5uaQfvQxb8';

function inspectDeck() {
  var deck = SlidesApp.openById(DECK_ID);
  var slides = deck.getSlides();
  var out = [];
  out.push('SLIDE SIZE: ' + deck.getPageWidth() + ' x ' + deck.getPageHeight());

  slides.forEach(function (s, i) {
    var bg = '';
    try { bg = s.getBackground().getSolidFill().getColor().asRgbColor().asHexString(); }
    catch (e) { bg = '(none/inherited)'; }
    out.push('');
    out.push('=== SLIDE ' + (i + 1) + '  layout=' + s.getLayout().getLayoutName() +
             '  bg=' + bg + ' ===');

    s.getPageElements().forEach(function (el) {
      var t = el.getPageElementType().toString();
      var geo = '[' + Math.round(el.getLeft()) + ',' + Math.round(el.getTop()) + ' ' +
                Math.round(el.getWidth()) + 'x' + Math.round(el.getHeight()) + ']';
      var desc = t + ' ' + geo;

      if (t === 'SHAPE') {
        var sh = el.asShape();
        desc += ' shape=' + sh.getShapeType();
        var txt = '';
        try { txt = sh.getText().asString(); } catch (e) {}
        if (txt && txt.trim()) {
          var style = sh.getText().getTextStyle();
          var fam = '', sz = '', col = '';
          try { fam = style.getFontFamily(); } catch (e) {}
          try { sz = style.getFontSize(); } catch (e) {}
          try { col = style.getForegroundColor().asRgbColor().asHexString(); } catch (e) {}
          desc += ' font=' + fam + '/' + sz + '/' + col;
          desc += ' TEXT="' + txt.replace(/\n/g, '\\n').substring(0, 110) + '"';
        } else {
          desc += ' (no text)';
        }
        try {
          var f = sh.getFill();
          if (f.getType().toString() === 'SOLID')
            desc += ' fill=' + f.getSolidFill().getColor().asRgbColor().asHexString();
        } catch (e) {}
      } else if (t === 'IMAGE') {
        var src = '';
        try { src = el.asImage().getContentUrl().substring(0, 60); } catch (e) {}
        desc += ' img';
      } else if (t === 'LINE') {
        desc += ' line';
      } else if (t === 'GROUP') {
        desc += ' group of ' + el.asGroup().getChildren().length;
      } else if (t === 'TABLE') {
        var tb = el.asTable();
        desc += ' table ' + tb.getNumRows() + 'x' + tb.getNumColumns();
      }
      out.push('  ' + desc);
    });
  });

  var text = out.join('\n');
  Logger.log(text);
  return text;
}
