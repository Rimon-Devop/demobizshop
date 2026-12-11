"""Banner image slots for every demo site: unique ID, size, where it goes, and the image-generation prompt.
Writes docs/banners/banner-manifest.json (read by the Word generator and, later, by the placement script).
Run: python3 tools/banners.py"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Size presets: (width, height, aspect label, composition rule added to every prompt of that type)
TYPES = {
    "SLIDE": (1920, 840, "16:7 wide banner", "Wide banner composition: main subject placed in the right third of the frame, the left 55% is calm, uncluttered and slightly darker so white headline text can sit on it"),
    "HERO": (1920, 1080, "16:9 full-screen hero", "Full-screen hero composition: subject right of centre, generous empty space on the left for a headline, keep the subject inside the centre 60% so it survives a vertical mobile crop"),
    "SIDE": (800, 500, "8:5 side banner", "Small side banner: subject centred, the bottom third simple and darker so a short white caption can sit on it"),
    "BANNER": (1600, 600, "8:3 wide promo strip", "Wide promotional strip: subject in the right half, the left half clean and softly lit for a headline"),
    "EDIT": (1200, 1500, "4:5 portrait tile", "Portrait editorial tile: subject fills the upper two thirds, the bottom quarter simple and darker for a caption"),
    "COLL": (1200, 1600, "3:4 tall collection tile", "Tall portrait collection tile: subject centred and elegant, the bottom quarter darker for a caption"),
    "SQUARE": (1200, 1200, "1:1 square", "Square product hero: subject centred with breathing room on all sides"),
    "OG": (1200, 630, "1.91:1 social share image", "Social-share card: subject on the right half, the left half plain for a logo and title added later"),
    "MAIN": (1600, 1200, "4:3 landscape", "Landscape lifestyle photo: subject on the right two thirds, soft background on the left"),
}
STYLE = ("Photorealistic commercial photography, shot on a full-frame camera with a prime lens, natural soft light, shallow depth of field, "
         "true-to-life colours, fine detail, premium e-commerce advertising look, not illustrated, not 3D-rendered, not cartoon")
NO_TEXT = "No text, no letters, no numbers, no logos, no brand names, no watermark, no frames, no borders"
NEGATIVE = ("text, letters, typography, watermark, logo, brand name, label text, cartoon, illustration, 3D render, CGI, flat vector, "
            "plastic skin, extra fingers, deformed hands, distorted face, oversaturated, blurry, low resolution, collage, border, frame")
PEOPLE = "Bangladeshi people with natural skin texture, modest and respectful clothing, candid natural expression"

# site, demo folder, palette note, [(id, type, placement, subject)]
SITES = [
 ("ShopShuru main website", "", "deep green #0f5132 and warm amber accents", [
  ("MAIN-HERO-01", "MAIN", "Main site hero (behind the phone mockup)", f"A young Bangladeshi woman entrepreneur at a wooden table packing online orders into kraft boxes, jars of honey and ghee and a laptop showing an online shop beside her, warm afternoon window light in a small Dhaka home workspace. {PEOPLE}"),
  ("MAIN-OG-01", "OG", "Link preview image (Facebook/WhatsApp share)", "Flat-lay of kraft delivery boxes, a smartphone, a laptop and Bangladeshi products (honey jar, ghee jar, folded saree, jewellery box) on a deep green linen surface, top-down view, soft daylight"),
 ]),
 ("Shotej Mart — supershop (Ghorer Bazar style)", "bazar", "deep green #0b6b4a with amber #f59e0b", [
  ("BZ-SLIDE-01", "SLIDE", "Home slider 1 — Sundarbans honey", "A glass jar of dark golden raw honey with a wooden dipper pouring honey, a piece of wild honeycomb beside it, on a rustic wooden table, dark warm brown background, backlit so the honey glows amber"),
  ("BZ-SLIDE-02", "SLIDE", "Home slider 2 — date palm patali gur", "Round blocks of Bangladeshi date-palm jaggery (patali gur) stacked on a woven bamboo tray with a clay pot, winter morning light and soft mist, rural courtyard feeling, warm brown tones"),
  ("BZ-SLIDE-03", "SLIDE", "Home slider 3 — mustard oil", "A clear glass bottle of golden cold-pressed mustard oil with yellow mustard flowers and mustard seeds around it, a blurred bright yellow mustard field in the background, fresh green and gold tones"),
  ("BZ-SIDE-01", "SIDE", "Side banner beside slider — premium dates", "A ceramic bowl full of glossy premium Ajwa and Medjool dates on dark wood with a brass Ramadan lantern softly glowing behind"),
  ("BZ-WIDE-01", "BANNER", "Wide banner — oil & ghee", "A Bangladeshi kitchen counter with a jar of golden ghee, a bottle of mustard oil and a brass bowl of steaming rice, soft morning light, warm homely mood"),
 ]),
 ("Khati Ghor — organic food (classic)", "organic", "warm orange #e07b16 and brown", [
  ("ORG-SLIDE-01", "SLIDE", "Slider 1 — Sundarbans honey", "A jar of raw Sundarbans honey on a wooden board with a honeycomb frame and mangrove leaves, golden hour light, rich amber tones"),
  ("ORG-SLIDE-02", "SLIDE", "Slider 2 — patali gur", "Freshly made date-palm patali gur cooling on a banana leaf, a clay hari pot and a sliced piece showing the soft inside, winter village morning light"),
  ("ORG-SLIDE-03", "SLIDE", "Slider 3 — gawa ghee", "Homemade golden gawa ghee in a glass jar with a brass spoon, a small clay pot of butter and a warm paratha beside it, soft kitchen light"),
  ("ORG-PROMO-01", "BANNER", "Promo strip — ghani mustard oil", "A traditional wooden oil ghani press with fresh golden mustard oil flowing into a steel pot, mustard seeds scattered, warm rustic light"),
 ]),
 ("Glow Kotha — beauty (classic)", "beauty", "rose pink #d6336c", [
  ("BTY-SLIDE-01", "SLIDE", "Slider 1 — vitamin C serum", "An amber glass dropper bottle of vitamin C serum on a pale pink stone surface with orange slices and soft water ripples, clean bright beauty studio light"),
  ("BTY-SLIDE-02", "SLIDE", "Slider 2 — moisturiser", "An open jar of white moisturising cream with a smear of cream texture, on a blush pink background with soft shadows of leaves, luxurious skincare look"),
  ("BTY-PROMO-01", "BANNER", "Promo strip — skincare combo", "Three unbranded skincare bottles (cleanser, serum, sunscreen tube) arranged on pink and white stone blocks, soft daylight, minimal premium composition"),
 ]),
 ("Rongdhonu — fashion (classic)", "fashion", "charcoal black with warm gold #c8963e", [
  ("FSN-SLIDE-01", "SLIDE", "Slider 1 — jamdani saree", f"A Bangladeshi woman wearing a fine handwoven jamdani saree in deep magenta with gold motifs, standing by an old brick wall with soft evening light. {PEOPLE}"),
  ("FSN-SLIDE-02", "SLIDE", "Slider 2 — premium panjabi", f"A Bangladeshi man in a cream cotton panjabi with fine embroidery on the placket, standing in a sunlit courtyard with arches. {PEOPLE}"),
  ("FSN-PROMO-01", "BANNER", "Promo strip — three-piece combo", "Neatly folded colourful lawn cotton three-piece sets (kameez, salwar, dupatta) stacked on a wooden shelf in a boutique, soft warm light"),
 ]),
 ("Alonkar — jewellery (classic)", "jewelry", "navy #1f3a5f and gold", [
  ("JWL-SLIDE-01", "SLIDE", "Slider 1 — bridal kundan set", "A gold-plated kundan necklace set with matching earrings displayed on a dark navy velvet bust, dramatic soft spotlight, sparkling gold details"),
  ("JWL-SLIDE-02", "SLIDE", "Slider 2 — gold bangles", f"Close-up of a Bangladeshi bride's hands with mehendi wearing stacked gold-plated bangles, red saree fabric in the background, warm light. {PEOPLE}"),
  ("JWL-PROMO-01", "BANNER", "Promo strip — gift box", "Gold jhumka earrings in an open dark navy gift box with a satin ribbon and a handwritten card, soft studio light"),
 ]),
 ("Single-product landing (honey)", "landing", "warm amber and brown", [
  ("LND-HERO-01", "SQUARE", "Landing page hero product photo", "A jar of raw Sundarbans honey with honey dripping from a wooden dipper, a piece of honeycomb and mangrove leaves, warm backlight, centred product shot"),
  ("LND-WHY-01", "SQUARE", "'Why our honey' section photo", "A honey collector's hands holding a fresh wild honeycomb dripping honey, Sundarbans mangrove forest softly blurred behind"),
 ]),
 ("Offer landing (serum)", "landing-offer", "orange to rose gradient tones", [
  ("LOF-PROD-01", "SQUARE", "Product card photo", "An amber glass serum dropper bottle standing on a peach-coloured podium with orange slices and soft shadows, bright clean beauty light, centred"),
 ]),
 ("Maintenance page", "maintenance", "black #0b0b0b and gold #d4a843", [
  ("MNT-BG-01", "HERO", "Dark background behind the page", "Gold jewellery pieces resting on black silk in very low light, mostly dark frame with soft gold highlights, moody luxury atmosphere"),
 ]),
 ("Fresh Green Bazar (T1)", "t1-green-bazar", "fresh green #097f00", [
  ("T1-SLIDE-01", "SLIDE", "Slider 1 — pure food at home", "A Bangladeshi kitchen table with a basket of fresh vegetables, jars of honey and ghee, bags of rice and lentils, fresh green leaves, bright morning light, fresh green mood"),
  ("T1-SLIDE-02", "SLIDE", "Slider 2 — patali gur", "Round patali gur blocks on a woven tray with date palm sap in a clay pot, misty winter morning village light"),
  ("T1-BANNER-01", "BANNER", "Wide banner — oil & ghee", "Bottles of mustard oil and jars of ghee on a wooden shelf in a clean grocery store, green plants around, bright daylight"),
 ]),
 ("Herbal Gradient (T2)", "t2-herbal", "herbal green #009935", [
  ("T2-SLIDE-01", "SLIDE", "Slider — herbal skincare", "Unbranded herbal skincare bottles with fresh aloe vera leaves, neem leaves and turmeric root on a light green stone surface, fresh natural daylight"),
 ]),
 ("Mega Mart — pink (T3)", "t3-mart-pink", "hot pink #ed005d", [
  ("T3P-SLIDE-01", "SLIDE", "Slider 1 — vitamin C serum", "An amber dropper serum bottle with drops falling, on a glossy pink surface with orange slices, vibrant beauty advertising light"),
  ("T3P-SLIDE-02", "SLIDE", "Slider 2 — moisturising cream", "An open jar of rich cream on a deep magenta background with soft petals, luxurious glow"),
  ("T3P-SIDE-01", "SIDE", "Side banner — lipstick collection", "Five unbranded lipsticks in different red and pink shades standing in a row on a pink acrylic block, studio light"),
  ("T3P-SIDE-02", "SIDE", "Side banner — face wash", "An unbranded face-wash tube with soft white foam and water droplets on a pale pink tile"),
  ("T3P-BANNER-01", "BANNER", "Wide banner — skincare combo", "Cleanser, serum and sunscreen bottles (unbranded) arranged on pink podiums with soft shadows, clean beauty-store look"),
 ]),
 ("Gadget Mart — orange (T3)", "t3-mart-orange", "orange #ef5b1c with black", [
  ("T3O-SLIDE-01", "SLIDE", "Slider 1 — ANC headphones", "Matte black over-ear wireless headphones floating at an angle on a dark charcoal background with a subtle orange rim light, premium tech product shot, no logos"),
  ("T3O-SLIDE-02", "SLIDE", "Slider 2 — smartwatch", "A black smartwatch with a blank glowing screen on a dark slate surface with orange accent light, sleek tech look, no logos"),
  ("T3O-SIDE-01", "SIDE", "Side banner — earbuds", "White wireless earbuds with their open charging case on a concrete surface, soft studio light, no logos"),
  ("T3O-SIDE-02", "SIDE", "Side banner — bluetooth speaker", "A compact black fabric bluetooth speaker on a wooden desk next to a plant, warm light, no logos"),
  ("T3O-BANNER-01", "BANNER", "Wide banner — power bank", "A slim power bank charging a smartphone with a cable on a dark desk with an orange glow, tech advertising look, no logos"),
 ]),
 ("Easy Mart — blue (T3)", "t3-mart-blue", "royal blue #0045db", [
  ("T3B-SLIDE-01", "SLIDE", "Slider — everyday carry", "A modern grey laptop backpack with a laptop, headphones and a water bottle arranged beside it on a bright blue-tinted studio set, clean lifestyle tech look, no logos"),
  ("T3B-SIDE-01", "SIDE", "Side banner — work-from-home setup", "A tidy home office desk with a mechanical keyboard, wireless mouse and desk lamp, cool blue evening light, no logos"),
  ("T3B-SIDE-02", "SIDE", "Side banner — travel gear", "A travel flat-lay of a backpack, sunglasses, camera and passport wallet on a blue background, no logos"),
 ]),
 ("Library Green & Gold (T3b)", "t3b-library", "forest green #173f35 and gold #c9a227", [
  ("LIB-SLIDE-01", "SLIDE", "Slider 1 — reading", f"A young Bangladeshi woman in a hijab reading a hardcover book in a cosy library with wooden shelves, warm lamp light, forest green and gold tones. {PEOPLE}"),
  ("LIB-SLIDE-02", "SLIDE", "Slider 2 — Ramadan collection", "A prayer mat, wooden prayer beads and an elegant closed book with an ornate cover on a low wooden stand, soft golden window light, peaceful mood"),
  ("LIB-SIDE-01", "SIDE", "Side banner — children's books", "Colourful children's picture books stacked on a small wooden table with a toy and soft daylight, no readable titles"),
  ("LIB-SIDE-02", "SIDE", "Side banner — stationery", "A fountain pen, leather notebook and pencils on a dark green desk with a brass lamp, warm light"),
 ]),
 ("Royal Boutique (T4)", "t4-royal-boutique", "maroon #5c0308 and crimson", [
  ("T4-SLIDE-01", "SLIDE", "Slider — saree & kurti collection", f"Two Bangladeshi women models, one in a red silk saree and one in an embroidered maroon kurti, standing in a heritage hall with arches, rich warm light. {PEOPLE}"),
  ("T4-BANNER-01", "BANNER", "Wide banner — bridal jewellery with saree", "A gold bridal necklace laid on folded red Banarasi saree silk with fresh marigold flowers, warm luxurious light"),
 ]),
 ("Organic Editorial (T5)", "t5-organic-editorial", "green #159a4c with mint", [
  ("T5-SLIDE-01", "SLIDE", "Slider — royal spices", "Brass bowls of whole spices (cardamom, cinnamon, cloves, star anise, red chilli) and ground turmeric on a dark wooden table, steam from a pot of biryani behind, warm editorial food photography"),
  ("T5-SIDE-01", "SIDE", "Side banner — honey", "A honey jar with a wooden dipper on a linen cloth with mint leaves, bright airy light"),
  ("T5-SIDE-02", "SIDE", "Side banner — premium dates", "A white ceramic plate of premium dates with almonds and a glass of milk, bright airy editorial light"),
 ]),
 ("Cream Editorial Menswear (T6)", "t6-menswear", "cream #faf7f2 and black", [
  ("T6-HERO-01", "HERO", "Full-screen hero", f"Black-and-white editorial fashion portrait of a Bangladeshi man in a tailored dark blazer and shirt, leaning against a concrete wall, dramatic side light, magazine style. {PEOPLE}"),
  ("T6-BANNER-01", "BANNER", "Wide banner — experience centre", "A minimalist menswear showroom with shirts on wooden rails, cream walls and warm spotlights, no people, no signage"),
 ]),
 ("Atelier — blush (T7)", "t7-atelier-blush", "blush #fdede5, espresso #1f1815 and copper", [
  ("T7B-HERO-01", "HERO", "Full-screen hero", f"A Bangladeshi woman in an elegant blush pink chiffon saree with subtle gold border, soft glowing skin, standing by a sheer curtain in warm golden light, luxury fashion campaign. {PEOPLE}"),
  ("T7B-EDIT-01", "EDIT", "Edit tile 1 — saree", f"A Bangladeshi woman in a pastel silk saree walking through a sunlit veranda, soft focus background. {PEOPLE}"),
  ("T7B-EDIT-02", "EDIT", "Edit tile 2 — three-piece", f"A Bangladeshi woman in an embroidered cream three-piece with a dupatta, seated on a vintage chair, soft daylight. {PEOPLE}"),
  ("T7B-EDIT-03", "EDIT", "Edit tile 3 — skincare", "Unbranded skincare bottles and a jade roller on a blush marble tray with dried roses, soft morning light"),
 ]),
 ("Atelier — mocha (T7)", "t7-atelier-mocha", "cream #fef6eb and mocha #786044", [
  ("T7M-HERO-01", "HERO", "Full-screen hero", f"A Bangladeshi man in a tailored beige suit and white shirt standing in a warm-toned heritage building, confident pose, golden light, luxury menswear campaign. {PEOPLE}"),
  ("T7M-EDIT-01", "EDIT", "Edit tile 1 — shirts", "Neatly folded premium cotton shirts in cream, white and light blue on a walnut table with a leather belt, warm light"),
  ("T7M-EDIT-02", "EDIT", "Edit tile 2 — outerwear", f"A Bangladeshi man wearing a camel wool overcoat on a quiet city street at dusk. {PEOPLE}"),
  ("T7M-EDIT-03", "EDIT", "Edit tile 3 — shoes", "Brown leather brogue shoes on a wooden floor beside a leather bag, warm side light"),
 ]),
 ("Black & Gold Arabian (T8)", "t8-black-gold", "black #0d0d0d and gold #e6a30c", [
  ("T8-HERO-01", "HERO", "Full-screen hero", "An ornate crystal attar bottle with a gold cap on black marble, wisps of oud smoke curling around it, dramatic gold rim light, deep black background, luxury perfume campaign"),
  ("T8-COLL-01", "COLL", "Collection tile 1 — attar & perfume", "Three small ornate attar bottles with gold details on black velvet, soft gold light"),
  ("T8-COLL-02", "COLL", "Collection tile 2 — modest fashion", f"A Bangladeshi woman in an elegant black abaya with gold embroidery and a matching hijab, standing in a dim arched corridor, golden light. {PEOPLE}"),
  ("T8-COLL-03", "COLL", "Collection tile 3 — home decor", "A brass Moroccan lantern casting patterned light beside a bakhoor incense burner with rising smoke, dark warm room"),
  ("T8-COLL-04", "COLL", "Collection tile 4 — gifts", "A black gift box tied with a gold satin ribbon, an attar bottle and prayer beads beside it on dark marble, gold light"),
 ]),
]


def build():
    out = []
    for site, demo, palette, slots in SITES:
        for sid, typ, where, subject in slots:
            w, h, ar, comp = TYPES[typ]
            prompt = f"{subject}. {comp}. Colour mood: {palette}. {STYLE}. {NO_TEXT}."
            out.append(dict(id=sid, site=site, demo=demo, type=typ, width=w, height=h, aspect=ar, placement=where,
                            file=f"{sid}.jpg", prompt=prompt, negative=NEGATIVE))
    ids = [o["id"] for o in out]; assert len(ids) == len(set(ids)), "duplicate IDs"
    return out


if __name__ == "__main__":
    data = build()
    os.makedirs(os.path.join(ROOT, "docs", "banners"), exist_ok=True)
    json.dump(data, open(os.path.join(ROOT, "docs", "banners", "banner-manifest.json"), "w"), ensure_ascii=False, indent=1)
    print(len(data), "slots")
