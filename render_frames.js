const { Resvg } = require('@resvg/resvg-js');
const fs = require('fs');
const path = require('path');

const inputDir = process.argv[2];
const outputDir = process.argv[3];
fs.mkdirSync(outputDir, { recursive: true });

const fontFiles = [
  '/tmp/fonts/Barlow-Regular.ttf',
  '/tmp/fonts/Barlow-SemiBold.ttf',
  '/tmp/fonts/BarlowCondensed-Bold.ttf',
  '/tmp/fonts/BarlowCondensed-SemiBold.ttf',
  '/tmp/fonts/ShareTechMono-Regular.ttf',
];

const files = fs.readdirSync(inputDir).filter(f => f.endsWith('.svg')).sort();
for (const f of files) {
  const svg = fs.readFileSync(path.join(inputDir, f), 'utf8');
  const resvg = new Resvg(svg, {
    font: { fontFiles, loadSystemFonts: false, defaultFontFamily: 'Barlow' },
    fitTo: { mode: 'original' },
  });
  const png = resvg.render().asPng();
  fs.writeFileSync(path.join(outputDir, f.replace(/\.svg$/, '.png')), png);
}
console.log(inputDir, files.length, 'rendered');
