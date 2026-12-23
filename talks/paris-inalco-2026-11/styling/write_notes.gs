/**
 * Replace the Paris INALCO deck's speaker notes with the text from the
 * Google Doc, slide by slide.
 *
 * Doc:  https://docs.google.com/document/d/1MipGMhGSXiCV3lDPn3dR2YH8-_4d_lg5ptK-gobzoUY/edit
 * Deck: https://docs.google.com/presentation/d/1R4EkyZmexayknOsHDG1skEYvxympnf1eT5uaQfvQxb8/edit
 *
 * Run previewNotes() first: it prints old vs new per slide and changes
 * nothing. Then run writeNotes() to commit.
 *
 * Slides 15, 16, 21 carry no note in the doc and are left untouched.
 */
var DECK_ID = '1R4EkyZmexayknOsHDG1skEYvxympnf1eT5uaQfvQxb8';
var EXPECTED_SLIDES = 23;

var NOTES = {
  // slide 1 - Title (v1)
  1: 'I am here to reflect about the technological aspects of the same project. Let me start with explicating the title of this talk.',
  // slide 2 - Title (v2)
  2: 'first, a disclaimer: I use here Mayse - the yiddish term for מעשיה - because it sounded to me to be a catchier name that hasidic stories  - I do not intend to say here anything about the truth value of the stories, or their genres.',
  // slide 3 - The Mayse Machine
  3: 'I want to say a little more about the idea that it is a machine we are building, a machine that we are hoping will help us tackle our challenges. People that work with technology,  and promote it in their field, often do so at the expense of their predecessors and their \'technicality\'. They - we - are boasting new \'innovative\' method and tools by presenting the others as the non-technical. And often this is also adopted by the other side - that distances itself for the technical.\n I would rather go another way.  Before I talk about our \'mayse machine\' - Hasidic story machine I think we should start by halting and paying tribute to earlier mayse machines, because, if we think of it - the practice of creating, consuming and studying stories was really technical all along. The most conspicuous example is the printing press.  and not just the print machine- but everything that comes with it: the technology of of the book -, chaptering, typography, paratexts- . But even before print - in manuscripts - the very technology of writing, of course, but also going back to oral tradition: story making is a techne,  with its narrative devices, such as - starting with once upon a time… or the transmission framing  \'i heard from x who was the met y who told him so and so\'...\nSo you can say - now you are just using technology as metaphor - you broadened the concept too much. But this is partly my point: How much we extend the concept of the technicality - or techne - or of machinery - will lead to the questions of what techne or machine is - - indeed a question that should accompany us all along.',
  // slide 4 - The Mayse READING Machine
  4: 'also in consuming reading, we should acknowledge that academic reading is already a  very technical endeavor long before computers came to our lives: Scholars devised a machinery  of categories, analytic vocabularies, theories  - and those already have their own material machines: indices, for example.  not to mention the whole academic apparatus for managing material and authority resources - tenures and grant and students research assistants.\nMaking this acknowledgement may sound a bit like this practice common in north american conferences - paying tribute to the indigenous people who owned the lands we are currently in - but as I hope to show in a bit,  this analogy does not work all the way, and also, it is not just for paying tribute or for acknowledgement’s sake, but to shed light on the continuity of use in technologies, in tools, and focusing our attention to the questions that should be asked when tools add up or replace each other, on one hand, or move from one medium to the next.\nFor example: we can ask: has the narrative device of "I heard from someone"  - survived the entry into the world of the internet and social networks that we will hear about tomorrow?  and closer to the project we are dealing with here: what forms of indices or tagging systems continue to the world of digital databases as opposed to the world of the printed book or the card catalog, and then how should they function, if at all, in the age of large language models? questions of this accompany us again and again in the hasidic stories project, and recently they surround the question of the advent of AI.',
  // slide 5 - Title — Computational → agentic
  5: 'Back to the title of the talk:people working on the realms of the digital, the computational, -  often have this tendency of temporal chauvinism and short memory: looking down on previous methods and appropriating the terminology  for their activity, by narrowing concepts: what we do is always the real computational, real data science - machine learning, the real digital humanities, and ai. We keep talking about AI as this very recent new frontier - But in fact, the term artificial intelligence was already with us 70 years ago - the idea even longer. So AI is very much a dynamic and evolving concept. If for centuries only human intelligence could compute - the challenge of artificial intelligence was computing and this is what defined it - but when  methods imitating learning were developed, they became the core of the concept,  - just a few years ago people used the term \'AI\' to denote specifically machine learning. Shortly after than, the concept broadened to include pattern recognition and machine vision.  When large language models arrived they were called for sometime genAI, but very soon after that, people stopped calling it generative and Ai became just that - almost no one uses the AI today to mean what it meant a decade ago. And now, we are going through another revolution of the concept that has come to denote agentic ai',
  // slide 6 - Title — four generations (bullets)
  6: 'So what AI is am I talking about when I come to talk about our project - well, there’s the rub: Our project, has evolved during these conceptual revolutions and had to change and adapt its methodology every time: I am sure that you had - or will have - similar experience with your projects. As someone who works with scholars on grant application -  this makes the idea of a work-plan for a digital humanities project into a joke, if not a nightmare: how can you plan anything in times of such crazy technological accelleration?',
  // slide 7 - Our project grew up while AI did
  7: 'Gadi has already described our pipeline - after selecting editions, metadata and aquisition of scans we do layout analysis: recognition and classification of the regions on the page, then line detection.  The second step is the text detection, and the three - annotation and linking of places and persons, as well as annotation of themes or topics.\nEach of these steps has travelled during the time of our project: hand work on a digital platform, trained machine learning, then LLMs and agents. These are exciting times to live in but also feel very wasteful, almost destructive -',
  // slide 8 - Today: Agentic AI
  8: 'However, I feel like this is also changing with the arrival of agentic AI - or as Michal Rubin said yesterday- when claude code arrived . And why? Because now we don’t just dump the old ways, the old tools, the old methods - and replace them with this genius black-box chat who is also slightly mad sometimes - now our AI help is a dispatch, a controller - that has agents in the various methods and can send each of them in its adequate method.\nSo at the risk of mixing metaphors -  If we go back to the analogy I make with the tribute we paid to the indigenous previous technologies - it is not the same - because now we do not necessarily banish and inherit previous technologies, we incorporate them.',
  // slide 9 - Title — the PI
  9: 'one last time going back to the title. I opened with a disclaimer about the word mayse and a reflection about the concept of the machine, then talked about AI, but when I finally come to talk about tagging - there is one last clarification to be said about the PI, the principal investigator in our project. Gadi, the PI of the project, if I may classify him, he is of a special type of PIs.  He is a researcher that has his own interests, writes articles and books, but when he came to this project and specifically to the work of tagging the stories - asking what they are about and providing a smart access to them -  he did not come only with his own interests in heart but with an altruistic vision to serve the entire scholarly community. -so this is not a project for a cultural historian who wants to analyse hasidic stories, it is a project that intends to serve a digital corpus for the research of the hasidic story.  serve it to whom? to which community - well, first to the partners that Gadi mentioned but the idea of the partnership in general is to serve the joint fruits of their work to the world. So when we ask ourself, ok, what are these stories about, how do we tag them - in order to then serve them enriched, analysed and searchable through our digital platform -we have to take the world that we want it served to  -  the open and general  audience of this platform in order to determine the how.\nSo gadi did not come with his own analytic categories and research questions but was looking for a less subjective, less biased way of tagging them.  If I may borrow a philosophical metaphor from Thomas Nagel - what gadi was looking for is a "view from nowhere"',
  // slide 10 - Nagel: the view from nowhere
  10: 'can digital humanities methods suggest ways to tag stories \'from nowhere in particular\'? and if they can, would their tagging be valueable for us?\nThere are several attempts I could describe here but in the sake of jumping forward,I will answer quickly: not really. And let another philosopher explain why:',
  // slide 11 - Nietzsche: perspectives
  11: 'if knowledge is always situated, lets try and multiple situated perspectives.',
  // slide 12 - Five scholars around the table
  12: 'lets assemble around the table  scholars that will read from different angles…. this is what Gadi tried with the team, the limited budget and the challenge of the human',
  // slide 13 - The scheme: ~13 categories
  13: 'This is what we came up with. We manually annotated 9 editions, over six hundred stories,  with these 12 thematic categories that expound to 145 subcategories. I do not have enough time to discuss the difficulties and predicaments of tagging the editions and there is a lot I could say about it. It is enough to say - we have thousands of stories in our pipeline, and there is no way we can do it ourselves. So we turn to AI:',
  // slide 14 - AI: the more eyes, different eyes
  14: 'Ideally, we should start from scratch; create our expert forum with the help of artificial intelligence: experiment: let models tag according to our own guidelines as well as any tags they might think of. Are they consistent? are they as good as human research assistants?',
  // slide 17 - AI as tagger and reviewer: women?
  17: 'difference between models, and comparison with Human tagging: high (not perfect) precision, low recall. Gemini too literal. Claude does best job in applying.\n[Numbers: from editions/tag-audit/methodology.md and editions/llm-tagging/README.md, with caveats: model-judged] the guidelines and taggins circle',
  // slide 18 - AI as tagger and reviewer
  18: 'difference between models, and comparison with Human tagging: high (not perfect) precision, low recall\n[Numbers: from editions/tag-audit/methodology.md and editions/llm-tagging/README.md, with caveats: model-judged] the guidelines and taggins circle',
  // slide 19 - AI and Human maintaining the loop
  19: 'difference between models, and comparison with Human tagging: high (not perfect) precision, low recall\n[Numbers: from editions/tag-audit/methodology.md and editions/llm-tagging/README.md, with caveats: model-judged] the guidelines and taggins circle',
  // slide 20 - Folklore / IFA
  20: 'Turn to the room: folklorists, the IFA.',
  // slide 22 - Pending questions
  22: 'here or as final slide: back to close issues we opened:\nadequate technology?\nless memory limit, you can do more\nadequate technology?',
  // slide 23 - Let's talk!
  23: '1.[Draft] What we can share: corpus, TEI, tags, tools\nWhat we\'d like: [collaborations]\nhasidic-stories.org3: remember to close the canadian acknowledgement metaphor at a later stage: unlike this practice, our work with AI (and especially work with agentic llm) is assisted by and incorporates all previous technological layers).',
};

function notesShape_(slide) {
  var np = slide.getNotesPage();
  var shape = np.getSpeakerNotesShape();
  if (!shape) throw new Error('No speaker-notes shape on this slide.');
  return shape;
}

function previewNotes() {
  var slides = SlidesApp.openById(DECK_ID).getSlides();
  Logger.log('Deck has ' + slides.length + ' slides (expected ' + EXPECTED_SLIDES + ').');
  if (slides.length !== EXPECTED_SLIDES) {
    Logger.log('WARNING: slide count differs from the doc. Check the numbering before writing.');
  }
  Object.keys(NOTES).forEach(function (k) {
    var i = parseInt(k, 10);
    if (i > slides.length) { Logger.log('slide ' + i + ': MISSING from deck'); return; }
    var cur = notesShape_(slides[i - 1]).getText().asString().trim();
    var nw = NOTES[k];
    Logger.log('--- slide ' + i +
               '\n  OLD (' + cur.length + ' ch): ' + cur.substring(0, 90).replace(/\n/g, ' / ') +
               '\n  NEW (' + nw.length + ' ch): ' + nw.substring(0, 90).replace(/\n/g, ' / '));
  });
}

function writeNotes() {
  var slides = SlidesApp.openById(DECK_ID).getSlides();
  if (slides.length !== EXPECTED_SLIDES) {
    throw new Error('Deck has ' + slides.length + ' slides, expected ' + EXPECTED_SLIDES +
                    '. Slide numbers may have shifted - re-check before writing.');
  }
  var n = 0;
  Object.keys(NOTES).forEach(function (k) {
    var i = parseInt(k, 10);
    notesShape_(slides[i - 1]).getText().setText(NOTES[k]);
    n++;
  });
  Logger.log('Wrote notes to ' + n + ' slides. Untouched: slides with no note in the doc.');
}
