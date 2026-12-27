import sys;sys.path.insert(0,'/tmp/ar/esc')
import ver,json,math,bpy
from mathutils import Vector
# av.py arquivo.bin saída escala amostras
def faz(bi,sai,W=420,Hh=600,am=48,az=-14,el=13,larg=1.36,cy=.86):
    s=ver.cena();s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.look='None';s.view_settings.exposure=-.12;J=json.load(open(bi[:-4]+'.json'))
    for r in ver.le(bi):
        if r[0][:5]=='pisca':continue
        ver.poe(*r)
    ver.olhos(J);c=bpy.data.cameras.new('c');c.type='ORTHO';c.sensor_fit='HORIZONTAL';c.ortho_scale=larg;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);a=math.radians(az);e=math.radians(el);al=(0,cy,0);p=ver.v(al)+ver.v((math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)))*9;o.location=p;o.rotation_euler=(ver.v(al)-p).to_track_quat('-Z','Y').to_euler();s.camera=o
    s.render.resolution_x=W;s.render.resolution_y=Hh;s.cycles.samples=am;s.render.film_transparent=True;s.render.filepath=sai;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    for x in sys.argv[2:]:faz(f'/tmp/ar/esc/av/a{x}.bin',f'/tmp/ar/out/av{x}.png',am=int(sys.argv[1]));print('ok',x)
