# Builds works/img/<project>/NN.webp (+ NN-t.webp thumbnails) from the source files.
# Run: python tools/build_works.py   (from the briefs-site folder)
import os, json, shutil
from PIL import Image

HOME = 'C:/Users/hp/Desktop/'
D = HOME + 'Rafiq-38-Designs/07_التصاميم_والشعارات/'
GP = HOME + 'Rafiq-38-Designs/Google_Play_Rafiq/'
TB = HOME + 'Rafiq-38-Designs/01_التطبيقات/تربوي/'
DRV = 'C:/Users/hp/AppData/Local/Temp/claude/s/103209535336/scratchpad/drive/'
W = 'works/img/'

def drv(*nums):
    out = []
    for n in nums:
        for ext in ('png', 'jpg', 'webp'):
            p = f'{DRV}{n:03d}.{ext}'
            if os.path.exists(p):
                out.append(p); break
        else:
            raise SystemExit(f'missing drive {n}')
    return out

SRC = {
 'transit-tea': ['tools/raw/behance/transit-tea.webp'] + drv(103, 104, 101, 100, 99, 105, 106, 107, 108, 109, 110, 98),
 'tayba': drv(94, 92, 111, 112, 117, 118, 125, 124),
 'haniyeh': drv(69, 71, 70, 64, 62, 87, 88, 89, 91, 90, 65),
 'abu-ubaida-tr': drv(10, 8, 11, 32, 9, 14, 16, 42),
 'bio17': drv(1, 55, 54, 50, 45, 46, 47, 48, 49),
 'km': drv(20, 21, 22, 23, 24, 25, 26),
 'winter-univ': drv(28, 27),
 'unem': drv(41, 95, 131, 132, 133, 134, 135, 136, 137, 138, 139),
 'ouadane-gate': drv(2),
 'consumer': ['tools/raw/behance/ouadane-consumer.webp'],
 'ads': [f'tools/raw/behance/ad-{i:02d}.webp' for i in list(range(1, 19)) + [20, 21, 22, 23]],
 'targhiya': [D+'Targhiya_Logo/final/Targhiya_final_sheet.png', D+'Targhiya_Logo/final/Targhiya_horizontal.png',
              D+'Targhiya_Logo/final/Targhiya_vertical.png', D+'Targhiya_Logo/final/Targhiya_reversed.png',
              D+'Targhiya_Logo/options/Targhiya_10_options.png'],
 'chinguetti-id': [D+'chinguetti-modern-logo/preview-all-versions.jpg', D+'chinguetti-modern-logo/png/chinguetti-modern-stacked-color-1200px.png',
                   D+'chinguetti-modern-logo/png/chinguetti-modern-horizontal-reversed-1600px.png', D+'chinguetti-modern-logo/social/og-image-1200x630.jpg',
                   D+'مطبوعات/بطاقة العمل/بطاقة - الوجه الأمامي.png', D+'مطبوعات/بطاقة العمل/بطاقة - الوجه الخلفي.png'],
 'chinguetti-brochure': [D+f'مطبوعات/الكتيب/العربية/PNG/page-{i}.png' for i in range(1, 8)] + [D+'مطبوعات/الكتيب/Francais/PNG/page-1.png'],
 'ouadane-tower': [D+'association/logo.png'],
 'style-jeunes': [D+'style-jeunes-banner/style-jeunes-200x150-preview.jpg'],
 'rafiq-campaign': [D+f'rafiq-38/out/rafiq-{i:02d}.png' for i in range(1, 39)],
 'rafiq-ads': [D+f'Rafiq_Ads/{p}_{l}_{i}.png' for p in ('Mouallim', 'Ustadh') for l in ('AR', 'FR') for i in (1, 2, 3, 4)],
 'rafiq-brand': [D+'أيقونات_رفيق_المعلم/logo_full_1024.png', D+'أيقونات_رفيق_المعلم/play_feature_1024x500.png', D+'أيقونات_رفيق_المعلم/appstore_icon_1024.png'],
 'app-ustadh': [GP+'2_رفيق_الأستاذ/1_صور_المتجر/feature_graphic_1024x500.png'] + [GP+f'2_رفيق_الأستاذ/1_صور_المتجر/phone_screenshots_AR/{i:02d}.png' for i in range(1, 8)],
 'app-mouallim': [D+'أيقونات_رفيق_المعلم/play_feature_1024x500.png'] + [GP+f'1_رفيق_المعلم/1_صور_المتجر/phone_screenshots_AR/{i:02d}.png' for i in range(1, 7)],
 'app-akhlaa': [GP+'3_أخلاء/1_صور_المتجر/feature_graphic_1024x500.png'] + [GP+f'3_أخلاء/1_صور_المتجر/phone_screenshots_AR/{i:02d}.png' for i in range(1, 8)],
 'app-tarbawi': [TB+'الأيقونات/الشعار_الأصلي.png'] + [TB+'دليل_التطبيق/صور/'+n for n in
                 ('f_home.png', 'a_home.png', 'dk_r_home.png', 'f_prep.png', 'a_results.png', 'f_plan.png', 'dk_i_home.png', '00_login.png')],
 'site-vareni': ['tools/raw/sites/vareni-ar.png', 'tools/raw/sites/vareni-fr.png', 'tools/raw/sites/vareni-m.png'],
 'site-chinguetti': ['tools/raw/sites/chinguetti.png', 'tools/raw/sites/chinguetti-m.png'],
 'personal': [W+'video/profile.webp'],
 'app-slmp': ['tools/raw/sites/slmp.png'],
}

def flat(im):
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        bg = Image.new('RGB', im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[3])
        return bg
    return im.convert('RGB')

def save(src, dst_full, dst_thumb):
    im = flat(Image.open(src))
    f = im.copy(); f.thumbnail((1600, 6000)); f.save(dst_full, 'WEBP', quality=82, method=5)
    t = im.copy(); t.thumbnail((720, 6000))
    if t.height > 1100: t = t.crop((0, 0, t.width, 1100))
    t.save(dst_thumb, 'WEBP', quality=78, method=5)
    return f.size, t.size

def main():
    os.chdir('C:/Users/hp/Desktop/briefs-site')
    tmp = 'C:/Users/hp/AppData/Local/Temp/claude/s/103209535336/scratchpad/stage/'
    shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    # copy sources that live inside works/img first (they get replaced)
    staged = {}
    for k, files in SRC.items():
        staged[k] = []
        for i, f in enumerate(files):
            if f.startswith(W) or f.startswith('tools/raw/'):
                c = tmp + f.replace('/', '_'); shutil.copy(f, c); staged[k].append(c)
            else:
                staged[k].append(f)
    meta = {}
    for k, files in staged.items():
        d = W + k + '/'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        meta[k] = []
        for i, f in enumerate(files, 1):
            fs, ts = save(f, f'{d}{i:02d}.webp', f'{d}{i:02d}-t.webp')
            meta[k].append([fs[0], fs[1], ts[0], ts[1]])
    json.dump(meta, open('works/img/sizes.json', 'w'), separators=(',', ':'))
    print('ok', sum(len(v) for v in meta.values()), 'images')

main()
