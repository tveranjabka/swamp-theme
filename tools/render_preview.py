# Renders images/presets.png, the preset preview used in the README.
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import presets
from PIL import Image, ImageDraw, ImageFont
M='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'; S='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
fm=ImageFont.truetype(M,13); fs=ImageFont.truetype(S,14); fsb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
h=lambda x:'#'+x
code=[[('void','#CC7832'),(' ',None),('rtc_init','#FFC66D'),('() {','#A9B7C6')],
 [('  // TODO: sync source','#7F8A6E')],
 [('  rtc_t ','#FABD2F'),('t','#EDE5CF'),(' = { .','#A9B7C6'),('h','#EDE5CF'),(' = ','#A9B7C6'),('14','#FE8019'),(',','#6897BB'),(' };','#A9B7C6')],
 [('  HAL_RTC_Init','#BEF28A'),('(&','#A9B7C6'),('hrtc','#EDE5CF'),(')','#A9B7C6'),(';','#6897BB')],
 [('}','#A9B7C6')]]
W,H=380,190; cols=2; items=list(presets.PRESETS.items()); rows=(len(items)+1)//cols
img=Image.new('RGB',(cols*W+(cols+1)*20, rows*(H+44)+20),'#121110'); d=ImageDraw.Draw(img)
for i,(pid,(label,desc,p)) in enumerate(items):
    x=20+(i%cols)*(W+20); y=20+(i//cols)*(H+44)
    d.text((x,y),desc,font=fsb,fill='#E6DBB6'); d.text((x+d.textlength(desc,font=fsb)+10,y+1),label,font=fs,fill='#8A7C66')
    y+=26
    d.rectangle([x,y,x+W,y+H],fill=h(p['FR'])); d.rectangle([x+17,y+14,x+110,y+H-12],fill=h(p['SI'])); d.rectangle([x+17,y+24,x+110,y+38],fill=h(p['SE']))
    for j,(t,c) in enumerate([('main.c','#D8A657'),('rtc.c','#89B482'),('gpio.c','#E6DBB6'),('Inc','#E6DBB6')]):
        yy=y+44+j*17
        if j==1: d.rectangle([x+17,yy-2,x+110,yy+14],fill=h(p['SL'])); d.rectangle([x+17,yy-2,x+18,yy+14],fill=h(p['AC']))
        d.text((x+28,yy),t,font=fm,fill=c)
    d.rectangle([x+111,y+14,x+W,y+34],fill=h(p['TB'])); d.rectangle([x+111,y+14,x+170,y+34],fill=h(p['ED'])); d.rectangle([x+111,y+14,x+170,y+15],fill=h(p['AC']))
    d.text((x+120,y+18),'rtc.c',font=fm,fill='#EBDBB2'); d.rectangle([x+111,y+35,x+W,y+H-36],fill=h(p['ED']))
    for k,line in enumerate(code):
        xx=x+118; yy=y+40+k*17
        if k==2: d.rectangle([x+111,yy-1,x+W,yy+15],fill=h(p['HOV']))
        for t,c in line:
            if c: d.text((xx,yy),t,font=fm,fill=c)
            xx+=d.textlength(t,font=fm)
    d.rectangle([x+111,y+H-35,x+W,y+H-12],fill=h(p['SI'])); d.text((x+118,y+H-31),'$ make  [100%] fw.elf',font=fm,fill='#A9B665')
    d.rectangle([x,y,x+W,y+H],outline=h(p['SEAM']))
img.save('images/presets.png')
