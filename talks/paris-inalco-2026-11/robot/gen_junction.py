"""Wordless versions of the junction / dispatcher diagram (slide 6-7 variant).

Brief from Sinai: the idea of pipeline_roads_junction.html -- three roads all
connected to one junction, a controller directing each vehicle onto the road
that suits it (carriage -> cobbled road, jeep -> winding road, sports car ->
highway) -- but as a picture with NO TEXT AT ALL, in the deck's own style.

Four takes:
  j1  clean line drawing, the slide's own look, flat side-on schematic
  j2  same but a gentle bird's-eye perspective, roads receding
  j3  same as j1 with a little more ink and texture (cobbles, road markings)
  j4  the chapbook woodcut handling used for the horse panels, for comparison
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
    "(#B8863A) used only for the newest road and small highlights. No other colours. No gradients, "
    "no photographic texture, no drop shadows, no 3D rendering. "
)

SCENE = (
    "THE SCENE -- a diagram-like illustration of a road junction, seen from the side. "
    "ONE road enters from the left edge. It reaches a round paved junction plate where a single "
    "CONTROLLER stands: a small upright figure in a peaked cap, seen in plain silhouette-like outline, "
    "no facial features, one arm raised and pointing with a short baton. "
    "From that one junction, THREE separate roads fan out to the right, and all three are clearly "
    "JOINED to the junction -- they branch from the same point, like a fork, not three parallel stripes. "
    "TOP ROAD: an old rough COBBLED track, drawn as a stippled band of small round stones, curving gently "
    "upward; on it, travelling right, a horse-drawn wooden CARRIAGE with large spoked wheels, one horse in "
    "harness at the front facing right. "
    "MIDDLE ROAD: a narrow WINDING road, a smooth S-curve snaking to the right; on it, travelling right, "
    "a boxy four-wheel-drive JEEP with chunky tyres and a spare wheel on the back. "
    "BOTTOM ROAD: a wide straight modern HIGHWAY in the gold-ochre accent, perfectly level, raised slightly "
    "on short piers like a viaduct; on it, travelling right, a low sleek SPORTS CAR with a few speed lines "
    "behind it. "
    "Each vehicle sits properly ON its own road surface, wheels touching the road, all three facing and "
    "moving to the right, away from the junction. The controller's raised baton gestures toward the three "
    "roads, as if having just sent each vehicle onto the road that suits it. "
    "Composition: wide landscape, 16:9, the junction and controller at the left third, the three roads "
    "opening out across the rest of the frame to the right edge. Generous empty cream space; uncluttered. "
    "No buildings, no landscape, no people other than the controller, no trees, no clouds. "
)

STYLE_LINE = (
    "Style: an elegant minimal LINE DRAWING for an academic slide, like a fine pen-and-ink technical "
    "illustration in a well-set book. Clean confident outlines of even, fairly thin weight; everything "
    "drawn in outline only, almost no fill; the cream paper shows through the vehicles. Restrained and "
    "quiet, more diagram than picture. Vehicles simplified to their clearest recognisable silhouette. "
)

PROMPTS = {
 'j1': STYLE_LINE + PALETTE + SCENE + NOTEXT,

 'j2': STYLE_LINE + PALETTE + SCENE +
   "Vary the viewpoint: instead of a flat side view, a gentle raised three-quarter view, as if looking "
   "down on the junction from a low hill, so the three roads recede slightly into the distance as they "
   "run to the right. Keep it flat and graphic, with no realistic perspective rendering or shading. "
   + NOTEXT,

 'j3': STYLE_LINE + PALETTE + SCENE +
   "Allow a little more ink and texture than a bare outline: visible individual cobblestones on the top "
   "road, light dashed centre markings on the winding road, fine hatching under the raised highway and "
   "beneath each vehicle to seat it on the road. Still flat, graphic and uncluttered, never photographic. "
   + NOTEXT,

 'j4': ("Style: a woodcut illustration from an old printed chapbook, black ink on warm cream paper with a "
   "slight sepia tone. Bold confident outlines of even weight, flat areas of plain cream and plain black, "
   "simple blocky cross-hatching used sparingly for shadow only. Simplified and stylised, never realistic, "
   "no fine engraving detail, no gradients. One scene filling the whole image edge to edge, with no frame, "
   "no ruled border and no paper margin. ") + SCENE + NOTEXT,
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
    usage.append({'name': name, 'saved': saved,
                  'prompt_tokens': u.prompt_token_count,
                  'output_tokens': u.candidates_token_count,
                  'total': u.total_token_count})
    print(name, 'saved' if saved else 'NO IMAGE', usage[-1]['total'], 'tokens')
json.dump(usage, open(os.path.join(HERE, 'usage_junction.json'), 'w'), indent=1)
