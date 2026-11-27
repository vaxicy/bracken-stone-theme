// Bracken & Stone Theme — bracken green over pale stone
import { readFile } from 'node:fs/promises';

const PALETTE = {
  stone: '#E8E5E0',
  moss: '#6A8464',
  deepMoss: '#446344',
  sage: '#AAA090',
  ink: '#26302A',
};

export class Bracken {
  constructor(grove = 'North grove') {
    this.grove = grove;
    this.palette = PALETTE;
    this.tones = Object.keys(PALETTE).filter((k) => k !== 'ink');
  }

  blend(from, to, ratio = 0.5) {
    const parse = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
    const [a, b] = [parse(from), parse(to)];
    return '#' + a.map((v, i) => Math.round(v * (1 - ratio) + b[i] * ratio)
      .toString(16).padStart(2, '0')).join('');
  }

  async readGrove(file) {
    const content = await readFile(file, 'utf8');
    return { grove: this.grove, tones: this.tones.length,
             lines: content.split('\n').filter(Boolean).length, content };
  }
}

const bracken = new Bracken();
console.log(`moss wash: ${bracken.blend(PALETTE.moss, PALETTE.stone)}`);
