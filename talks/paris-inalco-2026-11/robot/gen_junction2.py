"""Round 2 of the wordless junction image.

Round 1 result (j1-j4): the drawing quality was fine and no text appeared, but
three of four put the JEEP on the highway beside the sports car and left the
winding road empty. Only j4 got all three pairings right, but it came out in
heavy black woodcut rather than the deck's warm cream-and-gold palette.

So round 2: j3's clean line style and palette, j4's correct pairings, stated
much more forcefully, plus an explicit 16:9 wide frame.
"""
import os, sys, json
from google import genai

for line in open('/Users/sinairusinek/Documents/GitHub/Hasidigital/.env'):
    if '=' in line and not line.startswith('#'):
        k, v = line.strip().split('=', 1)
        os.environ.setdefault(k, v.strip().strip('"').strip("'"))
client = genai.Client(api_key=os.environ.get('GEMINI_API_KEY') or os.environ.get('GOOGLE_API_KEY'))
MODEL = 'gemini-2.5-flash-image'
HERE = os.path.dirname(os.path.abspath(__file__))

NOTEXT = (
    "CRITICAL: there must be ABSOLUTELY NO LETTERS, WORDS, NUMBERS, LABELS, CAPTIONS, SIGNPOSTS, "
    "ROAD SIGNS, LICENCE PLATES, TITLES OR SIGNATURES anywhere in the image. Any sign or marker shown "
    "must be blank. The picture must carry its whole meaning without a single written character. "
)

PALETTE = (
    "Palette: warm cream paper background (#F3EDE1) filling the whole image, drawn in dark warm "
    "brown-black ink (#2B251E) with muted stone-grey (#C9BBA3) and a single warm gold-ochre accent "
    "(#B8863A) used only for the straight modern highway and small highlights. No other colours, and in "
    "particular NO pure black fills and no heavy black woodcut areas. No gradients, no photographic "
    "texture, no drop shadows, no 3D rendering. "
)

STYLE = (
    "Style: an elegant minimal LINE DRAWING for an academic slide, like a fine pen-and-ink technical "
    "illustration in a well-set book. Clean confident outlines of even, fairly thin weight; vehicles drawn "
    "in outline only with the cream paper showing through them; no solid black shapes. Restrained and "
    "quiet, more diagram than picture. A little texture is welcome: individual cobblestones on the old "
    "track, light dashed centre markings on the winding road, fine hatching under the raised highway. "
)

PAIRING = (
    "THE SINGLE MOST IMPORTANT REQUIREMENT -- each road carries EXACTLY ONE vehicle, and they must not be "
    "swapped or doubled up:\n"
    "(1) The UPPER road is an old rough COBBLED track of small round stones, curving gently upward to the "
    "right. The ONLY thing on it is a horse-drawn wooden CARRIAGE with large spoked wheels and one horse "
    "in harness at the front. No motor vehicle anywhere near this road.\n"
    "(2) The MIDDLE road is a narrow WINDING road, a smooth snaking S-curve running to the right. The ONLY "
    "thing on it is a boxy four-wheel-drive JEEP with chunky off-road tyres and a spare wheel on the back, "
    "its four wheels planted on the winding road surface. The jeep must be ON THIS WINDING ROAD and NOWHERE "
    "ELSE -- do not put the jeep on the highway.\n"
    "(3) The LOWER road is a wide straight modern HIGHWAY in gold-ochre, perfectly level and raised on "
    "short piers like a viaduct. The ONLY thing on it is a low sleek SPORTS CAR with a few speed lines "
    "behind it. No other vehicle shares the highway.\n"
    "Three roads, three vehicles, one each. All three vehicles face and travel to the right. "
)

SCENE = (
    "THE SCENE -- a diagram-like illustration of a road junction. ONE road enters from the left edge and "
    "reaches a round paved junction plate. On that plate stands a single CONTROLLER: a small upright figure "
    "in a peaked cap, drawn in plain simple outline with no facial features, one arm raised holding a short "
    "baton, gesturing toward the roads as if having just sent each vehicle onto the road that suits it. "
    "From that one junction THREE roads fan out to the right, and all three are visibly JOINED to it, "
    "branching from the same point like a fork -- never three separate unconnected stripes. "
    + PAIRING +
    "Composition: a WIDE 16:9 LANDSCAPE image, much wider than it is tall, filling the frame edge to edge. "
    "The junction and controller sit at the left, the three roads open out across the rest of the frame and "
    "run off the right edge. Generous empty cream space above and below; uncluttered. No buildings, no "
    "landscape, no trees, no clouds, and no people other than the controller. "
)

PROMPTS = {
 'k1_junction': STYLE + PALETTE + SCENE + NOTEXT,
 'k2_junction': STYLE + PALETTE + SCENE +
   "Draw it flat and strictly side-on, like a cross-section diagram, with no perspective at all. " + NOTEXT,
 'k3_junction': STYLE + PALETTE + SCENE +
   "Draw it in a gentle raised three-quarter view, as if seen from a low hill, so the roads recede "
   "slightly as they run right -- but keep it flat and graphic, never photographic. " + NOTEXT,
}

which = sys.argv[1:] or list(PROMPTS)
usage = []
for name in which:
    r = client.models.generate_content(model=MODEL, contents=PROMPTS[name])
    saved = False
    for part in r.candidates[0].content.parts:
        if getattr(part, 'inline_data', None):
            open(os.path.join(HERE, name + '.png'), 'wb').write(part.inline_data.data)
            saved = True
    u = r.usage_metadata
    usage.append({'name': name, 'saved': saved, 'prompt_tokens': u.prompt_token_count,
                  'output_tokens': u.candidates_token_count, 'total': u.total_token_count})
    print(name, 'saved' if saved else 'NO IMAGE', usage[-1]['total'], 'tokens')
json.dump(usage, open(os.path.join(HERE, 'usage_junction2.json'), 'w'), indent=1)
