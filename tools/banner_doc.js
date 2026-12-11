// Builds docs/banners/ShopShuru-Banner-Prompts.docx from docs/banners/banner-manifest.json
// Run: node tools/banner_doc.js
const fs = require("fs"), path = require("path");
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, HeadingLevel,
  AlignmentType, LevelFormat, BorderStyle, PageNumber, Footer, Header } = require("docx");

const ROOT = path.join(__dirname, "..");
const M = JSON.parse(fs.readFileSync(path.join(ROOT, "docs/banners/banner-manifest.json"), "utf8"));
const SITE_URL = "https://rimon-devop.github.io/demobizshop/";
const FONT = "Arial", GREEN = "0F5132", LIGHT = "E8F3EC", GREY = "666666";
const W = 11906 - 2 * 1152; // A4 width minus 0.8" margins = 9602 DXA
const border = { style: BorderStyle.SINGLE, size: 4, color: "D5DDD8" };
const borders = { top: border, bottom: border, left: border, right: border };
const cellPad = { top: 90, bottom: 90, left: 110, right: 110 };

const p = (text, o = {}) => new Paragraph({ spacing: { after: o.after ?? 120 }, alignment: o.align, children: [].concat(text).map((t) => (typeof t === "string" ? new TextRun({ text: t, font: FONT, size: o.size ?? 22, bold: o.bold, color: o.color }) : t)) });
const run = (text, o = {}) => new TextRun({ text, font: o.mono ? "Consolas" : FONT, size: o.size ?? 22, bold: o.bold, color: o.color, italics: o.italics });
const h = (text, level) => new Paragraph({ heading: level, children: [new TextRun({ text })] });
const bullet = (children, ref = "bullets") => new Paragraph({ numbering: { reference: ref, level: 0 }, spacing: { after: 80 }, children: [].concat(children).map((t) => (typeof t === "string" ? run(t) : t)) });
const cell = (children, width, fill) => new TableCell({ borders, width: { size: width, type: WidthType.DXA }, margins: cellPad, shading: fill ? { fill, type: ShadingType.CLEAR, color: "auto" } : undefined, children });

function table(cols, rows, headerFill = GREEN) {
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: cols,
    rows: rows.map((r, i) => new TableRow({ tableHeader: i === 0, cantSplit: true, children: r.map((c, j) => cell(c, cols[j], i === 0 ? headerFill : undefined)) })),
  });
}
const th = (t) => [new Paragraph({ children: [run(t, { bold: true, color: "FFFFFF", size: 20 })] })];

// ---------- intro ----------
const types = [...new Map(M.map((m) => [m.type, m])).values()];
const children = [
  new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun({ text: "Banner Image Prompts" })] }),
  p([run("ShopShuru demo websites · for generating in MUSE · ", { color: GREY }), run(`${M.length} images`, { bold: true, color: GREY })], { after: 240 }),

  h("How to use this document", HeadingLevel.HEADING_1),
  bullet("Pick a row, copy the prompt into MUSE and set the size shown in that row.", "steps"),
  bullet("Also paste the negative prompt below into MUSE's negative-prompt field (if MUSE has one).", "steps"),
  bullet([run("Save the image with its ID as the file name, exactly: "), run("T3O-SLIDE-01.jpg", { mono: true, bold: true }), run(". Capital letters, no spaces, .jpg.")], "steps"),
  bullet([run("Upload all images to one Google Drive folder named "), run("ShopShuru Banners", { bold: true }), run(". Sub-folders are fine.")], "steps"),
  bullet("Tick the ✓ box in this document when an image is done, then send me the folder name. I will place every image by its ID.", "steps"),

  h("Rules for every image", HeadingLevel.HEADING_1),
  bullet([run("No text in the image. ", { bold: true }), run("Headlines, prices and buttons are added by the website, so the image must be clean. If MUSE adds letters or logos, generate again.")]),
  bullet([run("Leave space for text. ", { bold: true }), run("Each prompt says where the empty area goes (usually the left side). Keep it.")]),
  bullet([run("Realistic only. ", { bold: true }), run("No cartoon, 3D or flat-colour look. Reject images with odd hands, faces or melted products.")]),
  bullet([run("No real brands. ", { bold: true }), run("No Apple, Samsung, Nike or other logos on products. Unbranded bottles and gadgets only.")]),
  bullet([run("Size. ", { bold: true }), run("Generate at the size in the table, or larger with the same shape. JPG, good quality, under 1 MB if possible.")]),
  bullet([run("People. ", { bold: true }), run("Bangladeshi models in modest, respectful clothing. Make sure no image looks like a real, known person.")]),

  h("Image sizes", HeadingLevel.HEADING_2),
  table([2000, 2300, 5302], [
    [th("Type"), th("Size (px)"), th("Used for")],
    ...types.map((t) => [[p(run(t.type, { bold: true, mono: true }), { after: 0 })], [p(`${t.width} × ${t.height}  (${t.aspect})`, { after: 0, size: 20 })], [p({ SLIDE: "Home sliders", HERO: "Full-screen heroes, dark backgrounds", SIDE: "Small banners beside the slider", BANNER: "Wide promo strips", EDIT: "Portrait edit tiles", COLL: "Tall collection tiles", SQUARE: "Landing page product photos", OG: "Link preview when shared on Facebook/WhatsApp", MAIN: "Main website hero" }[t.type], { after: 0, size: 20 })]]),
  ]),

  h("Negative prompt (use with every image)", HeadingLevel.HEADING_2),
  new Paragraph({ spacing: { after: 200 }, shading: { fill: "F4F6F5", type: ShadingType.CLEAR, color: "auto" }, border: { left: { style: BorderStyle.SINGLE, size: 18, color: GREEN, space: 8 } }, children: [run(M[0].negative, { size: 20 })] }),
];

// ---------- per site ----------
const sites = [...new Set(M.map((m) => m.site))];
for (const s of sites) {
  const rows = M.filter((m) => m.site === s);
  const demo = rows[0].demo;
  children.push(h(s, HeadingLevel.HEADING_1));
  children.push(p([run("Page: ", { color: GREY, size: 20 }), run(SITE_URL + (demo ? `demos/${demo}/` : ""), { color: GREY, size: 20 }), run(`   ·   ${rows.length} image${rows.length > 1 ? "s" : ""}`, { color: GREY, size: 20 })], { after: 140 }));
  children.push(table([560, 2600, 6442], [
    [th("✓"), th("ID · size · where"), th("Prompt (copy into MUSE)")],
    ...rows.map((m) => [
      [p("☐", { size: 28, after: 0, align: AlignmentType.CENTER })],
      [p(run(m.id, { bold: true, mono: true, color: GREEN, size: 22 }), { after: 60 }), p(`${m.width} × ${m.height}`, { size: 18, after: 40 }), p(run(m.placement, { size: 18, color: GREY }), { after: 40 }), p(run(`File: ${m.file}`, { size: 16, color: GREY, mono: true }), { after: 0 })],
      [p(run(m.prompt, { size: 19 }), { after: 0 })],
    ]),
  ]));
  children.push(p("", { after: 120 }));
}

children.push(h("After uploading", HeadingLevel.HEADING_1));
children.push(p("Send me the Drive folder name. I will download the images, check each one (size, no text, no logos), resize and compress them for fast loading, and place them on the websites by ID. Any image that fails the check comes back to you with a short reason so you can regenerate it."));

const doc = new Document({
  creator: "ShopShuru", title: "Banner Image Prompts",
  styles: {
    default: { document: { run: { font: FONT, size: 22 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", next: "Normal", run: { font: FONT, size: 48, bold: true, color: GREEN }, paragraph: { spacing: { before: 0, after: 80 }, keepNext: true } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 30, bold: true, color: GREEN }, paragraph: { spacing: { before: 320, after: 120 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 24, bold: true, color: "1C2420" }, paragraph: { spacing: { before: 240, after: 100 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: { config: [
    { reference: "bullets", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 300 } } } }] },
    { reference: "steps", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 360 } } } }] },
  ] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1152, bottom: 1152, left: 1152, right: 1152 } } },
    headers: { default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [run("ShopShuru · Banner prompts", { size: 16, color: GREY })] })] }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: ["Page ", PageNumber.CURRENT, " of ", PageNumber.TOTAL_PAGES], font: FONT, size: 16, color: GREY })] })] }) },
    children,
  }],
});
Packer.toBuffer(doc).then((b) => { const out = path.join(ROOT, "docs/banners/ShopShuru-Banner-Prompts.docx"); fs.writeFileSync(out, b); console.log("wrote", out); });
