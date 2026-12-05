from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W=H=1024
MAR=(107,18,38); DARK=(43,10,18); CREAM=(255,248,236); PAPER=(255,253,247)
GOLD=(214,164,65); TEAL=(18,102,102); INK=(28,24,24); GREY=(92,84,80)
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s):
    try: return ImageFont.truetype(FD+n,s)
    except: return ImageFont.truetype(FD+'DejaVuSans.ttf',s)
def fb(s): return ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf',int(s))
def fr(s): return ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf',int(s))
def fs(s): return F('DejaVuSerif-Bold.ttf',s)
img=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(img)
def rect(x,y,x2,y2,fill,outline=None,w=1): d.rectangle([x,y,x2,y2],fill=fill,outline=outline,width=w)
def wrap(t,font,maxw):
    words=t.split(); lines=[]; cur=''
    for wd in words:
        s=(cur+' '+wd).strip()
        if d.textlength(s,font=font)<=maxw: cur=s
        else:
            if cur: lines.append(cur)
            cur=wd
    if cur: lines.append(cur)
    return lines
def text(x,y,t,font,fill=INK,maxw=None,lh=None,maxlines=99):
    lines=wrap(t,font,maxw) if maxw else [t]
    lh=lh or int(font.size*1.12)
    for i,ln in enumerate(lines[:maxlines]): d.text((x,y+i*lh),ln,font=font,fill=fill)
    return y+min(len(lines),maxlines)*lh
def pin(x,y,n,r=11,fill=MAR):
    d.ellipse([x-r,y-r,x+r,y+r],fill=fill,outline=CREAM,width=2)
    t=str(n); f=fb(13 if n<10 else 11); d.text((x-d.textlength(t,font=f)/2,y-8),t,font=f,fill=CREAM)
# DATE CHECK left top
rect(0,0,340,100,(255,255,255),MAR,3)
rect(0,0,340,30,MAR); d.text((10,4),'DATE CHECK — NOT FRIDAY NEWS',font=fb(19),fill=CREAM)
text(10,36,'Thu 3 Dec: Kyiv mall attack · WMO El Niño · Kim leaves China · 1-tanker Hormuz claim · Gaza 22,500-tent figure. Dated, not today.',fr(15),INK,320,17,4)
# top centre
rect(340,0,700,100,(243,226,199))
d.text((352,8),'WORLD IN ONE PAGE',font=fb(38),fill=MAR)
text(354,48,'41 verified stories · 13 lead cards · every item sourced',fb(18),INK,334,20)
# number strip right top
rect(700,0,1024,100,DARK)
nums=[('-6,000','US Nov payrolls'),('6.00%','India repo rate'),('~$51,100','Bitcoin Fri'),('64','Papua + Kendari')]
for i,(a,b) in enumerate(nums):
    x=708+(i%2)*158; y=6+(i//2)*47
    d.text((x,y),a,font=fb(25),fill=GOLD); d.text((x,y+27),b,font=fr(14),fill=CREAM)
# HERO left middle
rect(0,100,340,610,PAPER,MAR,3)
rect(0,100,340,132,MAR); d.text((10,105),'1 · INDONESIA · PAPUA',font=fb(21),fill=CREAM)
# hero scene: mountains, houses, sun
rect(10,140,330,300,(247,214,170))
d.ellipse([258,152,306,200],fill=GOLD)
d.polygon([(10,300),(90,190),(165,300)],fill=(86,110,72))
d.polygon([(110,300),(205,175),(330,300)],fill=(52,84,62))
for hx in (35,105,185,255):
    rect(hx,262,hx+42,300,(255,240,214)); d.polygon([(hx-4,264),(hx+21,240),(hx+46,264)],fill=MAR)
    rect(hx+16,278,hx+27,300,DARK)
d.text((12,308),'62 DEAD IN PAPUA',font=fb(42),fill=MAR)
d.text((12,352),'+2 IN KENDARI',font=fb(42),fill=INK)
text(12,392,'Police announced Friday: 69 injured and 11,111 displaced; Wamena recorded 39 of the dead. The main unrest was 1–2 December — not all deaths occurred Friday.',fr(19),INK,316,22,6)
rect(12,532,328,566,(243,226,199)); d.text((18,539),'TOTAL IN SERIES: 64 DEAD',font=fb(21),fill=MAR)
d.text((12,576),'Reuters · AP   ·   OFFICIAL',font=fb(17),fill=TEAL)
# 12 lead cards grid middle-top
cards=[
('2','RUSSIA · NUCLEAR','5 die at Sarov centre','Workers killed Thu night 3 Dec, disclosed Fri. Powder charge exploded in conventional ammo unit; radiation normal, no public threat.','Reuters · AP · OFFICIAL'),
('3','UKRAINE · WAR','Explosives plant hit','Kyiv says Sverdlov plant in Dzerzhinsk was struck overnight; Arsenal 53 also targeted. Governor: 2 industrial sites damaged by drones.','Reuters · Ukraine GS · REPORTED'),
('4','GAZA · AID','“Disaster zones”','Winter committee Fri calls displacement sites disaster zones, urges move to higher ground. 22,500-tent figure was announced Thu.','Anadolu · ANTARA · REPORTED'),
('5','IRAN · HORMUZ','CLAIM: 3 tankers','IRGC claims 3 tankers hit mines and burned overnight — 2 north of Khasab, 1 near Musandam. Unverified; no names or casualties given.','AP · Arab News · CLAIM'),
('6','RUSSIA · UK/FRANCE','Transcript row grows','UK envoy Nigel Casey in Moscow Fri calls Burnham–Macron transcript fake; Paris summons senior Russian official in protest.','Reuters · AP · CONFIRMED'),
('7','UNITED STATES · JOBS','Payrolls fall 6,000','November payrolls -6,000 vs +90,000 forecast. Unemployment 4.1% to 4.0% as labour force shrank; October revised to +144,000.','Reuters · BLS · OFFICIAL'),
('8','INDIA · RATES','RBI hikes to 6.00%','Repo rate +50bp from 5.50%, MPC vote 5–1. October retail inflation 6.09%, above 6% cap; “calibrated tightening” stays.','RBI · Reuters · OFFICIAL'),
('9','MARKETS · CRYPTO','Bitcoin tests $50,000','BTC near $51,100 Friday, lowest since Aug 2024. US spot Bitcoin ETFs lost $715.6m Thursday. Friday snapshot, not a close.','CoinDesk · Reuters · TODAY'),
('10','TECH · OPENAI','Revenue ~$50bn, flat','WSJ: annualised revenue to November ~$50bn, flat ~2 months, ~20% below Q4 internal target. Nvidia down ~4% in early trade.','WSJ · Investopedia · REPORTED'),
('11','SOUTH KOREA · COURTS','Yoon term cut to 23 yrs','Seoul appeals court Fri cuts Yoon Suk Yeol 30 to 23 years in North Korea drone case. Kim Yong-hyun 23 years; Yeo In-hyung 10.','Reuters · Yonhap · CONFIRMED'),
('12','NORTH KOREA · SUB','Nuclear sub nears','S. Korean military intel: exterior of first nuclear-powered sub, said 8,700t, in final construction. Reactor and launch timing unclear.','Reuters · Yonhap · REPORTED'),
('13','SAUDI ARABIA · HOUTHI','Missile intercepted','Saudi air defence intercepts Houthi cruise missile toward Riyadh region Friday, second straight night. Four hurt by debris was Thursday.','Al Jazeera · Gulf News/SPA · REPORTED'),
]
cols=[TEAL,MAR,(146,92,20),(150,30,30),TEAL,(36,70,130),(180,96,20),(120,84,10),(70,70,140),TEAL,DARK,(140,100,30)]
for i,c in enumerate(cards):
    x=340+(i%3)*228; y=100+(i//3)*115; x2=x+228; y2=y+115
    rect(x,y,x2,y2,PAPER,(210,190,170),1)
    rect(x,y,x+7,y2,cols[i])
    pin(x+24,y+20,int(c[0]),12,cols[i])
    d.text((x+42,y+5),c[1],font=fb(14),fill=cols[i])
    d.text((x+42,y+21),c[2],font=fb(19),fill=INK)
    text(x+12,y+42,c[3],fr(14),INK,208,15,4)
    d.text((x+12,y2-15),c[4],font=fb(12),fill=GREY)
# middle band: claim watch / key context
rect(340,560,700,720,(255,244,220),MAR,2)
d.text((352,566),'CLAIM WATCH + CONTEXT',font=fb(25),fill=MAR)
text(352,596,'HORMUZ IS A CLAIM, NOT CONFIRMED: IRGC says 3 tankers mined overnight Friday. Separate from the 1-tanker claim Thu 3 Dec and a similar claim 1 Dec.',fr(17),INK,336,19,4)
rect(352,678,688,710,MAR); d.text((360,684),'VERIFY BEFORE YOU SHARE',font=fb(21),fill=CREAM)
# MAP middle right, 13 pins
rect(700,560,1024,720,(222,238,240),TEAL,2)
d.text((710,564),'MAP · 13 LEAD PINS',font=fb(22),fill=DARK)
# stylised continents
for poly,col in [([(715,605),(790,592),(815,625),(770,660),(725,650)],(170,196,150)),([(760,655),(800,655),(790,700),(765,695)],(170,196,150)),([(845,595),(930,585),(985,610),(950,650),(870,645),(840,620)],(190,205,160)),([(855,645),(915,640),(935,690),(885,705),(860,675)],(214,190,140)),([(930,650),(1005,642),(1015,690),(955,700)],(170,196,150))]:
    d.polygon(poly,fill=col)
pins=[(985,682),(905,600),(880,608),(862,630),(885,642),(850,602),(745,618),(905,648),(770,640),(730,625),(955,618),(962,610),(875,655)]
for i,(x,y) in enumerate(pins,1): pin(x,y,i,10,MAR if i in (1,5) else TEAL)
d.text((710,700),'1 Papua · 5 Hormuz CLAIM · pins = lead order',font=fb(15),fill=DARK)
# MASTHEAD maroon left bottom
rect(0,610,340,950,MAR)
d.text((16,626),'THE DAILY',font=fb(26),fill=GOLD)
d.text((14,656),'FRIDAY',font=fb(72),fill=CREAM)
d.text((14,728),'4 DECEMBER',font=fb(64),fill=CREAM)
d.text((14,792),'2026',font=fb(76),fill=GOLD)
text(16,868,'One page. Forty-one stories. Dates checked, claims labelled.',fr(19),CREAM,308,22,3)
# ALSO 14-41 bottom right, two columns
rect(340,720,1024,950,PAPER,MAR,2)
d.text((350,724),'ALSO TODAY · 14–41',font=fb(24),fill=MAR)
also=[
'OECD lifts 2026 world growth to 3.2% — OECD·Reuters',
'EU: China tyre duties 23.89–24.01% — Reuters·MLex',
'Mercosur leaders meet in Montevideo — Reuters·CNA',
'Abby Choi ex-husband, in-laws get life — AP·BBC',
'Ethiopia amended constitution from 8 Dec — Abay·EBC',
'Paris “shadow fleet” talks, ~40 nations — Reuters·Le Monde',
'Estonia warns: shut Baltic if Russia attacks — RND·DW',
'Kyiv mourning; power 700MW of 1,600MW — Reuters·SRN',
'4 Syrian officers’ bodies reach Damascus — SANA·MEE',
'Trump: Putin unlikely at Florida G20 — AP·NY Post',
'Bolton sentencing Fri; 5 yrs sought — Reuters·AP',
'Japan eyes ¥70tn defence budget — Reuters·Traders Union',
'France to back Tesla assisted driving in EU — Reuters',
'6 EU public banks plan €500m defence funds — Reuters',
'Tesla assisted-driving upgrade, China — Reuters',
'Kioxia files US listing, ¥2.2tn buyback — Reuters',
'AirAsia carbon surcharge RM2–RM15 — Reuters·AFP',
'Sensex +429.57 to 83,796.94 — Hindu BL·TradeBrains',
'STOXX 600 -0.25% to 654.91 early — Reuters·Sharecast',
'Brent ~$93; gold ~$3,735/oz Fri — Moneycontrol·Hindu BL',
'Verstappen fastest Abu Dhabi FP1 1:26.381 — BBC·F1i',
'Valverde extends Real Madrid deal to 2031 — Reuters',
'Andhra chase 204/5, reach SMAT final — IANS',
'KL Rahul India ODI vice-captain — Reuters·ESPN',
'Amarinder quits BJP, rejoins Congress — Hindu BL',
'Kenyan mother Muthoni returns home — People Daily',
'M5.3 quake near Lata, Solomon Is. — USGS',
'Baroda beat Vidarbha, meet Andhra Sun — HW Scores',
]
for i,t in enumerate(also):
    col=i//14; row=i%14; x=350+col*342; y=752+row*14
    d.text((x,y),str(i+14),font=fb(13),fill=MAR)
    d.text((x+24,y),t,font=fr(13),fill=INK)
# TICKER bottom
rect(0,950,1024,1024,DARK)
d.text((12,958),'TICKER  US payrolls -6,000  •  RBI 6.00%  •  BTC ~$51,100  •  Brent ~$93  •  Gold ~$3,735  •  Sensex 83,796.94',font=fb(21),fill=CREAM)
d.text((12,988),'Sources on every card · Hormuz = CLAIM · DATE CHECK separates Thu 3 Dec from Friday 4 Dec 2026',font=fr(17),fill=GOLD)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png')
img.save(out); print(out,img.size)
