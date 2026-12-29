# Course and lesson format

## course.json

```json
{"id": "coffee", "title": "Coffee Brewing",
 "modules": [{"title": "Foundations", "color": "sand",
              "lessons": [{"id": "extraction", "title": "What Extraction Is"}]}]}
```

Lesson ids are unique kebab-case and match `lessons/<id>.json`. An unwritten lesson shows as "soon".
Colors everywhere: `sand green violet orange blue teal rose red grey`.

## lessons/<id>.json

| Field | Content |
|---|---|
| `title`, `summary` | summary is one sentence with a promise |
| `minutes`, `level` | about 1 minute per step; `beginner`, `intermediate`, `advanced` |
| `metrics` | `[{"id","label"}]`, 0-5, shown above the diagram |
| `legend` | `[{"id","label","color"}]`, one per kind of moving dot |
| `goals` | `[{"text","step"}]`, 4-5; ticked when the reader reaches that step |
| `sources` | `[{"title","url"}]`, at least 2; steps cite them by number, from 1 |
| `illustrative` | optional; short note on which numbers are made up for the example |
| `steps` | 7-13 steps |

## Step

| Field | Content |
|---|---|
| `short` | stepper label, 14 characters at most |
| `chapter` | `setup problem technique solution tradeoff insight recap`; the last step is `recap` |
| `title` | a claim or event ("The price changed. The cache didn't."), not a topic name |
| `body` | list of 1-3 paragraphs; only `` `code` ``, `**new term**`, `*emphasis*` work |
| `callout` | optional `{"kind": "insight" or "tip" or "warn", "text"}` |
| `changes` | optional; what changed in the scene, starting `+`, `−` or `~` |
| `metrics` | `{"id": "25 ms"}` or `{"id": {"value": "stale", "tone": "bad"}}`; tone is `good` or `bad` |
| `sources` | optional `[1, 3]` |
| `scene` | the diagram |

## Scene

```json
{"entities": {
   "shop":  {"x": 0, "y": 0, "color": "blue", "icon": "🏪", "label": "shop", "tags": [{"text": "CPU 92%", "tone": "red"}]},
   "store": {"type": "cylinder", "x": 4, "y": -2, "color": "violet", "label": "stock"}},
 "links": {"q": {"from": "shop", "to": "store", "label": "how many left?"}},
 "flows": [{"route": ["q"], "kind": "ask", "bounce": true, "rate": 0.8}]}
```

**Entity types.** Pick the shape that looks like the thing. A screen full of identical cubes tells the reader nothing, so keep `block` rare. `cylinder`, `papers` and `coins` also work as bars compared by `height`.

| Kind | Types |
|---|---|
| people and machines | `person`, `robot`, `screen` (laptop), `server`, `gear` (process, code) |
| things | `papers` (`height` grows the stack), `envelope`, `coins` (`height` grows the pile), `building`, `shield` |
| containers and flow | `cylinder` (store, tank), `funnel` (filter, selection), `cloud` (idea, message, outside service) |
| abstract | `sphere`, `hex`, `pyramid`, `block`, `tile` (flat: place, stage, cell) |
| not solid | `panel` (text card: `title`, `lines`; a line starting `=` is bold, `#` is muted; two or more spaces start a new column, so pad with spaces to line numbers up), `zone` (floor area behind others: `w`, `d`) |

`robot`, `screen`, `papers` and `envelope` have no room for an `icon`; the others show one.
Options: `size` (half-width, default 0.9), `height` (each shape has its own default; set it to show quantity), `z` (lift), `state` (`hot` = red, `off` = faded), `icon` (one emoji), `label`, `tags`.

**Links** run along the floor. `via: [[x, y]]` adds corners. `style`: `dashed` or `off`. **Flows** are dots along a route of link ids; `"-q"` runs a link backwards, `bounce` goes there and back, `rate` is dots per second, `kind` is a legend id.

### Placing things

The view is isometric. +x goes right and down, +y goes left and down. So:

- a row across the screen: `(-4,4) (0,0) (4,-4)`
- top to bottom: `(-3,-3) (0,0) (3,3)`
- keep linked entities at least 4 apart, or link labels cover them
- stay within -7 to 7, with at most about 7 entities

Keep an entity's **id and position the same across steps**. The player animates by id, so a stable id moves or grows while a new id fades in; that is how the reader sees what changed. The camera zooms to fit each step, so one far-away entity shrinks everything in it.

The build warns when text or blocks overlap. Move the entity, shorten the label, or drop a tag.

### Scenes for any subject

| Idea | Scene |
|---|---|
| process, supply chain, metabolism | blocks in a row, a flow through them |
| comparison, growth, budget | blocks of different `height` with value tags |
| cause and feedback | loop of links, `rate` rising with the effect |
| places, factions, anatomy | `zone` areas with tiles inside |
| failure or bottleneck | `state: hot`, flow slowed or removed |
| timeline | tiles in a row, the current one coloured, the others `off` |
| formula or ledger | `panel` beside the thing it describes |
| recap | the finished scene, or one panel summing up |
