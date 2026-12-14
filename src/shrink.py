# 상품 사진을 작게 만들어 small/ 에 같은 경로로 저장 (png → webp 데이터, 이름은 그대로)
import os, sys
from PIL import Image
OUT = '/tmp/claude-0/-home-user/8d194d83-0768-5b58-9a9e-bbb3e9abeee9/scratchpad/small/'
BIG = ('yk', 'diagram', 'fig', 'link_card', 'front_park', 'pharmacist', 'customer', 'patient')
def small(p):
    out = OUT + p
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(p): return out
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im = Image.open(p); MX = 1024 if any(k in p for k in BIG) else 512
    if max(im.size) > MX: im = im.copy(); im.thumbnail((MX, MX), Image.LANCZOS)
    if p.endswith('.png'): im.save(out, 'WEBP', quality=86, method=4)
    else: im.convert('RGB').save(out, 'JPEG', quality=85, optimize=True)
    return out
if __name__ == '__main__':
    for p in sys.argv[1:]: print(small(p))
