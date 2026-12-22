// src/ içindeki tek dosyalık oyundan (index.html, en.html) Capacitor web paketi (www/) üretir.
import { readFileSync, writeFileSync, mkdirSync, cpSync, rmSync } from 'node:fs';
rmSync('www', { recursive: true, force: true });
mkdirSync('www', { recursive: true });
cpSync('public', 'www', { recursive: true });
cpSync('fonts', 'www/fonts', { recursive: true });
for (const f of ['index.html', 'en.html']) {
  let s = readFileSync('src/' + f, 'utf8');
  const n0 = s.length;
  s = s.replace(/<link rel="stylesheet" href="https:\/\/fonts\.googleapis\.com[^>]*>/, '<link rel="stylesheet" href="fonts/fonts.css">')
       .replace(/<meta name="viewport"[^>]*>/, '<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">')
       .replace(/<meta name="claude:[^>]*>\n?/g, '')
       .replace(/window\.__t=\{[\s\S]*?\}; \/\/ denge testi için/, '')
       .replace('</head>', '<script src="native.js"></script>\n<style>html,body{background:#12121f;overscroll-behavior:none;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}#stage{height:calc(100dvh - var(--safe-area-inset-top,env(safe-area-inset-top)))!important;margin:var(--safe-area-inset-top,env(safe-area-inset-top)) auto 0!important}footer{padding-bottom:calc(12px + var(--safe-area-inset-bottom,env(safe-area-inset-bottom)))!important}#shop,#day,#mey,#p0,#p1,#p2,#p3,#p4{padding-bottom:var(--safe-area-inset-bottom,env(safe-area-inset-bottom))}</style>\n</head>');
  if (s.includes('fonts.googleapis') || s.includes('window.__t=')) throw new Error(f + ': dönüştürme eksik kaldı');
  writeFileSync('www/' + f, s);
  console.log('www/' + f, (s.length / 1024).toFixed(0) + ' KB (kaynak ' + (n0 / 1024).toFixed(0) + ' KB)');
}
