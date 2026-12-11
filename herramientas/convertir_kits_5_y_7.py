import sys,os,glob
import numpy as np
from PIL import Image
from scipy import ndimage
K5=glob.glob('/home/claude/kit5/*/art')[0]; K7=glob.glob('/home/claude/kit7/*/assets')[0]
OUT='/home/claude/game/a/'
def clean(im):
    a=np.array(im.convert('RGBA'));al=a[...,3]
    lab,n=ndimage.label(al>24)
    if n>1:
        sz=ndimage.sum(np.ones_like(al),lab,range(1,n+1));big=sz.max()
        H,W=al.shape;keep=np.zeros(n+1,bool)
        for i in range(1,n+1):
            if sz[i-1]==big: keep[i]=True;continue
            ys,xs=np.where(lab==i)
            edge=ys.min()==0 or xs.min()==0 or ys.max()==H-1 or xs.max()==W-1
            keep[i]= (not edge) and sz[i-1]>30
        m=keep[lab]; a[...,3]=np.where(m|(al<=24)&ndimage.binary_dilation(m,iterations=3),al,0)
    im=Image.fromarray(a);bb=im.getbbox();return im.crop(bb) if bb else im
def save(im,name,maxw=None,q=86,doclean=True,crop=None):
    im=Image.open(im) if isinstance(im,str) else im
    if crop: im=im.crop(crop)
    if im.mode=='RGBA' and doclean: im=clean(im)
    if maxw and im.width>maxw: im=im.resize((maxw,round(im.height*maxw/im.width)),Image.LANCZOS)
    im.save(OUT+name+'.webp',quality=q,method=5); return im.size
J=os.path.join
jobs=[]
B5=J(K5,'backgrounds');B7=J(K7,'backgrounds')
print('o_clear',save(J(B5,'morro_clear_1920x1080.jpg'),'o_clear',crop=(0,0,1920,560),q=80))
print('o_fog',save(J(B5,'morro_dense_camanchaca_1920x1080.jpg'),'o_fog',crop=(0,0,1920,620),q=80))
print('o_under',save(J(B5,'morro_underwater_1920x1080.jpg'),'o_under',q=78))
print('z_day',save(J(B7,'01_plaza_fiesta_dia_1920x1080.jpg'),'z_day',crop=(0,0,1920,525),q=82))
print('z_night',save(J(B7,'02_plaza_memoria_noche_1920x1080.jpg'),'z_night',crop=(0,0,1920,425),q=82))
print('z_dawn',save(J(B7,'03_bahia_amanecer_1920x1080.jpg'),'z_dawn',crop=(0,0,1920,425),q=82))
C=J(K5,'characters')
for k,f in [('p03','03_perched_alert'),('p04','04_calling'),('p05','05_worried'),('p07','07_singing'),('p08','08_off_key'),('p12','12_group_cheer')]:save(J(C,'pelu/right',f+'.png'),'o_'+k,400)
for k,f in [('c03','03_kelp_peek'),('c04','04_frightened'),('c07','07_clap'),('c08','08_clear_note'),('c12','12_joyful_cheer')]:save(J(C,'chispa/right',f+'.png'),'o_'+k,400)
for k,f in [('g02','02_listen'),('g04','04_low_note'),('g05','05_middle_note'),('g06','06_high_note'),('g10','10_courage_cheer'),('g12','12_finale')]:save(J(C,'penguins/right',f+'.png'),'o_'+k,400)
for k,f in [('l01','01_lounging'),('l04','04_worried'),('l05','05_hesitant_hum'),('l06','06_loud_note'),('l07','07_comic_cough'),('l08','08_approving')]:save(J(C,'don_lobo/right',f+'.png'),'o_'+k,400)
for i,f in enumerate(sorted(glob.glob(J(C,'tunka/chorus/right/*.png'))),1):save(f,'o_t%02d'%i,420)
F=J(K5,'camanchaca/forms')
for k,f in [('f01','01_shy_cloud'),('f03','03_static_wall'),('f05','05_hollow_mask'),('f06','06_trembling_bank'),('f07','07_cracked_cloud'),('f08','08_peaceful_drizzle')]:save(J(F,f+'.png'),'o_'+k,560)
E=J(K5,'camanchaca/effects')
for k,f in [('e13','13_chorus_ring'),('e14','14_sparkle_dissolve'),('e15','15_silver_drizzle'),('e10','10_turquoise_cut'),('e11','11_coral_cut'),('e12','12_gold_cut')]:save(J(E,f+'.png'),'o_'+k,400)
P=J(K5,'props')
for k,f in [('note','16_courage_note'),('rock','11_guano_rock'),('lh','01_lighthouse'),('lant','14_fog_lantern'),('cry','13_resonance_crystal')]:save(J(P,f+'.png'),'o_'+k,256)
T=J(K5,'tiles/morro')
for k,f in [('stack','15_eroded_stack'),('boul','13_boulders'),('mus','14_mussel_rock')]:save(J(T,f+'.png'),'o_'+k,256)
U=J(K5,'ui')
for k,f in [('call','12_friend_call_left'),('cl','09_courage_low'),('cm','10_courage_mid'),('cf','11_courage_full'),('med','15_courage_medallion')]:save(J(U,f+'.png'),'o_'+k,200)
# ch7
Y=J(K7,'characters/abuela_yaku')
for i in range(1,9):save(J(Y,'espiritu_%02d.png'%i),'z_y%d'%i,420)
save(J(Y,'yaku_base.png'),'z_yb',360)
for i in range(1,13):save(J(K7,'characters/tunka/final_cancion/crescendo_%02d.png'%i),'z_cr%02d'%i,360)
CO=J(K7,'collectibles')
for i,f in enumerate(sorted(glob.glob(J(CO,'nota_0*.png'))),1):save(f,'z_n%d'%i,160,doclean=False)
EF=J(K7,'effects')
for i in range(1,6):save(J(EF,'lluvia_de_luz_%02d.png'%i),'z_rain%d'%i,512,doclean=False)
for i in [2,5,8,11]:save(J(EF,'canto_siete_notas_%02d.png'%i),'z_ring%d'%i,320,doclean=False)
save(J(K7,'props/esqueleto_jorobada_plaza.png'),'z_skel',600)
save(J(K7,'props/11_boya_ruta_segura.png'),'z_boya',160)
