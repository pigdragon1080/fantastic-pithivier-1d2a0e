import base64, os
from shrink import small
s=open('src.html').read().replace('__PRODUCTS__',open('products.js.txt').read()+'\n'+open('f2_products.js.txt').read()+'\n'+open('f2_yakri.js.txt').read()).replace('__TIPS__',open('tips.js.txt').read())
# 파일 수 한도(512) 때문에 inline.txt 에 적힌 이미지는 페이지 안에 data URI 로 넣음
if os.path.exists('inline.txt'):
    for p in [l.strip() for l in open('inline.txt') if l.strip()]:
        mime = 'image/webp' if p.endswith('.png') else 'image/jpeg' # 작게 줄인 사본(png → webp)을 넣음
        s = s.replace('"'+p+'"', '"data:%s;base64,%s"' % (mime, base64.b64encode(open(small(p),'rb').read()).decode()))
open('index.html','w').write(s)
open('test.html','w').write(s.replace('\nstart();','\nstart();\nwindow.__t={stage,THREE,scene,player,goOutside,goInside,OUTSIDE,openCard,PRODUCTS,SHELVES,activate,goProduct,walkTo,camera,setFloor,rideElevator,ELEV,showPharmSpeech,CATALOG,renderer,warmOtherFloor,get FRONTDOOR(){return FRONTDOOR}};',1))
