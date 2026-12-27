"""Original create-reactor artwork. No generated app, data, network or external assets.

From repository root: blender -b -t 2 -P docs/brand/render-hero.py
Then follow docs/brand/README.md to make the web asset.
"""
from pathlib import Path
from math import pi, sin, cos
import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
s = bpy.context.scene
s.render.engine = "CYCLES"
s.cycles.samples = 80
s.cycles.use_denoising = False # distro Blender lacks the optional denoiser
s.cycles.max_bounces = 3
s.cycles.diffuse_bounces = 1
s.cycles.glossy_bounces = 2
s.cycles.transparent_max_bounces = 2
s.render.resolution_x = 1440
s.render.resolution_y = 720
s.render.resolution_percentage = 100
s.render.film_transparent = True
s.render.image_settings.file_format = "PNG"
s.render.image_settings.color_mode = "RGBA"
s.render.filepath = str(ROOT / "docs/brand/hero-render.png")
s.world.color = (.035,.035,.035)
s.view_settings.view_transform = "AgX"
s.view_settings.look = "AgX - Medium High Contrast"

def material(name, rgb, metallic=0, rough=.28, glow=0):
    m=bpy.data.materials.new(name)
    m.diffuse_color=(*rgb,1)
    m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*rgb,1)
    p.inputs["Metallic"].default_value=metallic
    p.inputs["Roughness"].default_value=rough
    p.inputs["Emission Color"].default_value=(*rgb,1)
    p.inputs["Emission Strength"].default_value=glow
    return m

ink=material("Obsidian display",(.004,.010,.026),.18,.24)
dark=material("Satin midnight base",(.032,.055,.11),.55,.28)
purple=material("Electric ultraviolet",(.33,.10,1),.18,.24,.18)
lavender=material("Luminous violet accent",(.68,.45,1),.05,.23,.32)
cyan=material("Reactor cyan",(.015,.68,1),.15,.20,.24)
aqua=material("Bright ice blue",(.04,.90,1),.08,.23,.43)
coral=material("Hot coral",(.98,.055,.29),.11,.23,.20)
orange=material("Tangerine", (1,.26,.015),.10,.23,.22)
lime=material("Lime check", (.32,1,.12),.10,.22,.37)
paper=material("Porcelain paper",(.89,.92,1),.04,.35,.13)
ivory=material("White UI glyph",(.80,.94,1),.02,.27,.42)

def finish(obj,mat,radius=0):
    obj.data.materials.append(mat)
    if radius:
        bevel=obj.modifiers.new("Rounded manufactured edge","BEVEL")
        bevel.width=radius
        bevel.segments=5
        obj.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return obj

def box(name, pos, dims, mat, radius=.08):
    bpy.ops.mesh.primitive_cube_add(size=1,location=pos)
    o=bpy.context.object
    o.name=name
    o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,mat,radius)

def sphere(name,pos,scale,mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=1,location=pos)
    o=bpy.context.object
    o.name=name
    o.scale=scale
    for face in o.data.polygons:
        face.use_smooth=True
    return finish(o,mat)

def line(name, pts, mat, radius=.035, closed=False, bezier=True):
    curve=bpy.data.curves.new(name,"CURVE")
    curve.dimensions="3D"
    curve.bevel_depth=radius
    curve.bevel_resolution=4
    spline=curve.splines.new("BEZIER" if bezier else "POLY")
    if bezier:
        spline.bezier_points.add(len(pts)-1)
        for p,co in zip(spline.bezier_points,pts):
            p.co=co
            p.handle_left_type=p.handle_right_type="AUTO"
    else:
        spline.points.add(len(pts)-1)
        for p,co in zip(spline.points,pts):
            p.co=(*co,1)
    spline.use_cyclic_u=closed
    o=bpy.data.objects.new(name,curve)
    bpy.context.collection.objects.link(o)
    return finish(o,mat)

def polygon(name, outline, center, depth, mat, radius=.035):
    x,y,z=center
    verts=[(x+a,y+d,z+b) for d in (-depth/2,depth/2) for a,b in outline]
    n=len(outline)
    faces=[tuple(range(n-1,-1,-1)),tuple(range(n,n*2))]
    faces += [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    obj=bpy.data.objects.new(name,mesh)
    bpy.context.collection.objects.link(obj)
    return finish(obj,mat,radius)

def glyph_check(name,x,y,z,scale,mat):
    line(name,[(x-.17*scale,y,z),(x-.045*scale,y,z-.12*scale),(x+.22*scale,y,z+.17*scale)],mat,.045*scale,bezier=False)

# The input: a terminal with a recognizable prompt and two configuration rows.
tx=-3.10
box("Terminal curved shell",(tx,.10,1.39),(2.35,.48,1.97),purple,.19)
box("Terminal smoked glass",(tx,-.185,1.39),(2.08,.14,1.68),ink,.125)
box("Terminal title strip",(tx,-.269,2.04),(1.91,.05,.08),lavender,.035)
for i,mat in enumerate([coral,orange,lime]):
    sphere("Terminal window indicator",(tx-.86+i*.16,-.306,2.04),(.038,.024,.038),mat)
line("Prompt chevron",[(tx-.70,-.298,1.70),(tx-.52,-.298,1.52),(tx-.70,-.298,1.34)],aqua,.055,bezier=False)
box("Prompt cursor",(tx-.22,-.298,1.33),(.32,.055,.075),aqua,.035)
for i,L in enumerate([.85,.59]):
    zz=1.00-.26*i
    box("Configuration choice box",(tx-.70,-.30,zz),(.17,.05,.17),lavender,.035)
    glyph_check("Checked choice",tx-.70,-.34,zz,.29,lime)
    box("Configuration choice line",(tx-.49+L/2,-.30,zz),(L,.052,.061),ivory,.026)
# Rounded foot, not a separate stacked slab.
box("Terminal curved foot",(tx,.13,.32),(1.42,.54,.27),dark,.13)

# The build: a real open folder and three individual source/config sheets.
fx=-.20
folder_back=[(-1.06,-.77),(1.06,-.77),(1.06,.71),(-.03,.71),(-.25,.96),(-1.06,.96)]
polygon("Folder back and tab",folder_back,(fx,.29,1.17),.16,orange,.13)
# Large sheets: clipped top-right corners and visible individual tab colors.
sheet=[(-.62,-.63),(.62,-.63),(.62,.48),(.36,.74),(-.62,.74)]
for i,(dx,y,z,mat) in enumerate([(-.40,.11,1.82,purple),(.03,.035,1.91,paper),(.40,-.04,1.77,cyan)]):
    polygon("Generated file %d"%i,sheet,(fx+dx,y,z),.075,mat,.06)
# The front documentation sheet shows a distinct code glyph.
line("Source left bracket",[(fx-.21,-.04,2.21),(fx-.38,-.04,2.05),(fx-.21,-.04,1.89)],purple,.037,bezier=False)
line("Source right bracket",[(fx+.21,-.04,2.21),(fx+.38,-.04,2.05),(fx+.21,-.04,1.89)],cyan,.037,bezier=False)
line("Source slash",[(fx-.11,-.04,1.84),(fx+.11,-.04,2.26)],dark,.036,bezier=False)
front=[(-1.10,-.72),(1.10,-.72),(1.04,.42),(-1.10,.42)]
polygon("Open folder front pocket",front,(fx,-.26,1.14),.18,coral,.12)
box("Folder label",(fx,-.385,1.31),(.83,.06,.23),paper,.07)
box("Folder label mark",(fx,-.43,1.31),(.50,.038,.06),dark,.026)

# The output: a finished React-style browser workspace with a sculpted atom
# and visible UI lines. This is conceptual, not a screenshot/build status.
rx=2.91
box("Browser continuous rounded frame",(rx,.18,1.43),(2.66,.47,2.12),cyan,.20)
box("Browser dark display",(rx,-.09,1.43),(2.38,.16,1.82),ink,.135)
box("Browser chrome bar",(rx,-.20,2.17),(2.22,.054,.19),dark,.08)
for i,mat in enumerate([coral,orange,lime]):
    sphere("Browser window control",(rx-.93+i*.16,-.245,2.17),(.042,.023,.042),mat)
box("Browser address",(rx+.25,-.25,2.17),(1.25,.04,.07),paper,.035)
# The atom is built from true tilted elliptical tubes and a luminous nucleus.
for i,ang in enumerate([0,pi/3,-pi/3]):
    pts=[]
    for k in range(96):
        t=2*pi*k/96
        a=.67*cos(t)
        b=.25*sin(t)
        pts.append((rx+a*cos(ang)-b*sin(ang),-.29+.028*i+.034*sin(t),1.47+a*sin(ang)+b*cos(ang)))
    line("React orbital ring %d"%i,pts,aqua,.037,closed=True,bezier=False)
sphere("React nucleus",(rx,-.37,1.47),(.095,.058,.095),aqua)
for i,span in enumerate([1.12,.78]):
    box("UI content line",(rx-.77+span/2,-.219,.86-.15*i),(span,.045,.063),ivory,.026)
# A small rounded output marker in the browser, not a real check result.
box("Conceptual project mark",(rx+.82,-.235,.81),(.30,.07,.30),lime,.10)
glyph_check("Project mark glyph",rx+.82,-.29,.81,.48,ink)
box("Browser curved foot",(rx,.22,.29),(1.51,.52,.23),dark,.11)

# A single graceful ribbon curls from terminal through the generated files
# and then rises toward the output. The wide orange/gold strip makes the
# configuration-to-project conversion legible without a branch/hub diagram.
def catmull(points,steps=16):
    vec=[Vector(x) for x in points]
    result=[]
    for i in range(len(vec)-1):
        a,b,c,d=vec[max(i-1,0)],vec[i],vec[i+1],vec[min(i+2,len(vec)-1)]
        for k in range(steps):
            t=k/steps
            result.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t))
    return result+[vec[-1]]

centers=catmull([(-3.68,-.22,.20),(-2.6,-.75,.28),(-1.45,-.84,.48),(-.4,-.85,.34),(.85,-.82,.23),(1.92,-.67,.39),(3.44,-.38,.61)])
verts=[]
for i,c in enumerate(centers):
    t=centers[min(i+1,len(centers)-1)]-centers[max(0,i-1)]
    across=Vector((-t.y,t.x,0)).normalized()*.21
    verts.extend([tuple(c-across+Vector((0,0,.045))),tuple(c+across+Vector((0,0,.045))),
                  tuple(c-across-Vector((0,0,.045))),tuple(c+across-Vector((0,0,.045)))])
faces=[]
for i in range(len(centers)-1):
    a=i*4
    b=a+4
    faces.extend([(a,b,b+1,a+1),(a+2,a+3,b+3,b+2),(a,a+2,b+2,b),(a+1,b+1,b+3,a+3)])
faces.extend([(0,1,3,2),tuple((len(centers)-1)*4+i for i in (0,2,3,1))])
mesh=bpy.data.meshes.new("Sculpted configuration ribbon")
mesh.from_pydata(verts,[],faces)
mesh.update()
ribbon=bpy.data.objects.new("Configuration ribbon",mesh)
bpy.context.collection.objects.link(ribbon)
finish(ribbon,orange,.018)
for poly in mesh.polygons:
    poly.use_smooth=True
# Glossy beads mark the movement without pretending to show live progress.
for p in [centers[22],centers[51],centers[82]]:
    sphere("Scaffold transformation marker",(p.x,p.y,p.z+.13),(.081,.081,.081),ivory)

def point_at(o,target):
    o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler()

def area(name,pos,energy,color,size):
    bpy.ops.object.light_add(type="AREA",location=pos)
    o=bpy.context.object
    o.name=name
    o.data.energy=energy
    o.data.color=color
    o.data.shape="DISK"
    o.data.size=size
    point_at(o,(0,0,1.0))

area("Large studio key",(1,-6,7),1200,(.86,.95,1),6)
area("Controlled violet rim",(-5,4,5),900,(.57,.62,1),5)
area("Warm edge",(5,4,4),700,(1,.81,.64),4)
bpy.ops.object.camera_add(location=(2.5,-12.6,6.25))
cam=bpy.context.object
point_at(cam,(-.1,0,1.36))
cam.data.type="ORTHO"
cam.data.ortho_scale=10.2
s.camera=cam
bpy.ops.render.render(write_still=True)
