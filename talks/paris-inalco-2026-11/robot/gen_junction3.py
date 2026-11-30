"""Round 3: j3's look, but the three roads MERGE BACK into one.

Sinai picked j3 and asked that the roads also rejoin. So the shape is now a
lens/eye: one road in from the left -> junction with the controller -> three
roads fan out, each with its own vehicle -> they converge again on the right
into a single road leaving the frame.

Two approaches, so we can compare:
  m1/m2/m3  fresh generations from a prompt describing the merge
  e1/e2     image-to-image edits of j3.png itself, which keeps its exact style
"""
import os, sys, json
from google import genai
from google.genai import types

for line in open('/Users/sinairusinek/Documents/GitHub/Hasidigital/.env'):
    if '=' in line and not line.startswith('#'):
        k, v = line.strip().split('=', 1)
        os.environ.setdefault(k, v.strip().strip('"').strip("'"))
client = genai.Client(api_key=os.environ.get('GEMINI_API_KEY') or os.environ.get('GOOGLE_API_KEY'))
MODEL = 'gemini-2.5-flash-image'
HERE = os.path.dirname(os.path.abspath(__file__))

NOTEXT = (
    "CRITICAL: ABSOLUTELY NO LETTERS, WORDS, NUMBERS, LABELS, CAPTIONS, SIGNPOSTS, ROAD SIGNS, "
    "LICENCE PLATES OR SIGNATURES anywhere in the image. Any sign shown must be blank. "
)

PALETTE = (
    "Palette: warm cream paper background (#F3EDE1) filling the whole image, dark warm brown-black ink "
    "(#2B251E), muted stone-grey (#C9BBA3), and one warm gold-ochre accent (#B8863A) used only for the "
    "straight modern highway. No other colours, no pure black fills, no heavy woodcut blacks, no "
    "gradients, no photographic texture, no drop shadows. "
)

STYLE = (
    "Style: an elegant minimal LINE DRAWING for an academic slide, a fine pen-and-ink technical "
    "illustration. Clean confident thin outlines; vehicles drawn in outline only with cream paper showing "
    "through them; no solid black shapes. Quiet and restrained, more diagram than picture. Light texture: "
    "individual cobblestones on the old track, dashed centre markings on the winding road, fine hatching "
    "under the raised highway. "
)

SHAPE = (
    "THE SHAPE OF THE PICTURE -- this is the key instruction. The road system forms a long closed LENS or "
    "EYE shape, lying on its side and stretched out horizontally:\n"
    "- A SINGLE road enters from the LEFT edge of the frame and arrives at a round paved junction plate.\n"
    "- On that plate stands ONE CONTROLLER: a small upright figure in a peaked cap, plain simple outline, "
    "no facial features, one arm raised holding a short baton, gesturing toward the roads.\n"
    "- From that junction the road SPLITS INTO THREE, fanning out to the right.\n"
    "- The three roads run side by side across the middle of the frame, each carrying its own vehicle.\n"
    "- Then, toward the RIGHT of the frame, the three roads CURVE BACK TOWARD EACH OTHER AND MERGE into "
    "ONE single road again, joining at a second meeting point, and that one road continues on and leaves "
    "the frame at the right edge.\n"
    "So: one road in, three roads in the middle, one road out. The three roads must visibly rejoin -- do "
    "NOT let them run off the right edge separately and do NOT leave any road a dead end. The merge on "
    "the right should mirror the split on the left. "
)

PAIRING = (
    "EACH ROAD CARRIES EXACTLY ONE VEHICLE, and these must not be swapped:\n"
    "(1) UPPER road: an old rough COBBLED track of small round stones. The only thing on it is a "
    "horse-drawn wooden CARRIAGE with large spoked wheels and one horse in harness. No motor vehicle near it.\n"
    "(2) MIDDLE road: a narrow WINDING road, a snaking S-curve. The only thing on it is a boxy "
    "four-wheel-drive JEEP with chunky off-road tyres. The jeep must be ON THE WINDING ROAD and nowhere "
    "else -- never on the highway.\n"
    "(3) LOWER road: a wide straight modern HIGHWAY in gold-ochre, level and raised on short piers like a "
    "viaduct. The only thing on it is a low sleek SPORTS CAR with a few speed lines behind it.\n"
    "All three vehicles face and travel to the right. "
)

FRAME = (
    "Composition: a WIDE LANDSCAPE image, much wider than tall. The junction and controller at the left, "
    "the three roads bulging apart across the middle, the merge at the right. Generous empty cream space "
    "above and below. No buildings, no landscape, no trees, no clouds, no people but the controller. "
)

PROMPTS = {
 'm1_merge': STYLE + PALETTE + SHAPE + PAIRING + FRAME + NOTEXT,
 'm2_merge': STYLE + PALETTE + SHAPE + PAIRING + FRAME +
   "Draw it nearly flat and side-on, like a cross-section diagram, with very little perspective. " + NOTEXT,
 'm3_merge': STYLE + PALETTE + SHAPE + PAIRING + FRAME +
   "Draw it in a gentle raised three-quarter view, as if from a low hill, so the roads recede slightly; "
   "keep it flat and graphic, never photographic. " + NOTEXT,
}

EDIT = (
    "Edit this illustration. Keep EVERYTHING about its existing style, palette, line weight, cream paper "
    "and the existing vehicles exactly as they are -- the horse-drawn carriage on the cobbled track, the "
    "jeep on the winding road, the sports car on the gold highway, and the controller on the round plate "
    "at the left. Make ONE change: at present the three roads run off the right edge separately. Instead, "
    "make the three roads CURVE BACK TOWARD EACH OTHER on the right-hand side and MERGE INTO ONE SINGLE "
    "ROAD, which then continues and leaves the frame at the right edge. The result should read as one road "
    "in at the left, three roads across the middle, one road out at the right -- a long closed lens shape. "
    "The merge on the right should mirror the fork on the left. Change nothing else. " + NOTEXT
)

which = sys.argv[1:] or (list(PROMPTS) + ['e1_merge', 'e2_merge'])
usage = []
src = os.path.join(HERE, 'j3.png')
for name in which:
    if name.startswith('e'):
        img = types.Part.from_bytes(data=open(src, 'rb').read(), mime_type='image/png')
        contents = [img, EDIT]
    else:
        contents = PROMPTS[name]
    r = client.models.generate_content(model=MODEL, contents=contents)
    saved = False
    for part in r.candidates[0].content.parts:
        if getattr(part, 'inline_data', None):
            open(os.path.join(HERE, name + '.png'), 'wb').write(part.inline_data.data)
            saved = True
    u = r.usage_metadata
    usage.append({'name': name, 'saved': saved, 'prompt_tokens': u.prompt_token_count,
                  'output_tokens': u.candidates_token_count, 'total': u.total_token_count})
    print(name, 'saved' if saved else 'NO IMAGE', usage[-1]['total'], 'tokens')
json.dump(usage, open(os.path.join(HERE, 'usage_junction3.json'), 'w'), indent=1)
