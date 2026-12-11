# M10 3D shape Steps: status (11 Dec 2026)

Scope (Ana, 11 Dec): M10 only, the shape counting Steps and the shapes library. The 2D/3D touch tool and the two
effort samples are not built. M11 (Steps layout) belongs to the other project (PR 31).

Built:
- lessons/player/shapes3d.js: the stock shape library (cube, cuboid / rectangular prism, triangular, pentagonal and
  hexagonal prisms, square, triangular and pentagonal pyramids, cylinder, cone, sphere; triangle, square, rectangle,
  rhombus, parallelogram, trapezoid, kite, quadrilateral, pentagon, hexagon, heptagon, octagon, circle, semicircle),
  each with named edges, faces and vertices (sides and corners in 2D); hidden parts worked out from the view and dashed.
- The counting Steps: one edge / face / vertex / side / corner lit per Next with its number and a big running count,
  hidden ones counted last, the total in the answer box, and a Why that fits the shape ("a triangular prism has
  3 + 3 + 3 = 9 edges (3 on each triangle end and 3 joining them)"). Several boxes in one problem ("faces □ edges □
  vertices □", "A pentagon has □ sides. A triangle has □ sides.") count one after the other.
- Word help on the last step (Ana, 11 Dec): what the name tells you, kid and ELL friendly ("Penta means 5, gon means angle (corner). A pentagon has 5 angles.", "Semi means half", prisms and pyramids described in plain words).
- One library (Tim, 11 Dec): the 3D shapes come from the 3D shapes touch tool's own solids (lessons/player/tools3d.js, same view and colours as the tool); only the pentagonal prism and pyramid, which the tool does not have, are built in shapes3d.js.
- probsteps.js: 4 small hooks (load the file, try the shape model first, draw it, use its Why).

Scan (92 lessons that ask about edges, faces, vertices, corners or sides; 400 problems): 84 problems now use the
shape Steps (before: base ten, number lines, counters or "Point to the larger number").
Left on their own steps on purpose: problems about a picture with no shape name (they count on the card's own
picture), more / fewer, in all, perimeter, nets, "Agree? Yes / No", naming the shape.
Tests: probsteps_test.js 279 passed, 0 failed.
Before / after: before-after.png.
