import React from 'react';
import {AbsoluteFill, Easing, Img, Sequence, interpolate, random, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT, clamp} from './brand';
import {Background, EndCard, SceneFade} from './shared';
import {MOD, ModuleScene} from './ModulosTour';

// Reels "caos na área de trabalho": um arquivo da fazenda vira vinte, três mostram áreas
// diferentes, um cartão de impacto, e tudo é sugado para dentro do PRUMO (mapa único).
// Linha do tempo fixa (30 quadros/s). Textos vêm do roteiro JSON (ver posts/2026-12-05-kml-certo).

export type CaosProps = {
  gancho: string[]; // legenda da área de trabalho (última linha com marca-texto)
  arquivos: string[]; // ~20 nomes de arquivo; o primeiro é o original
  legenda2: string[];
  janelas: {nome: string; area: string}[]; // 3 janelas
  soco: string[]; // cartão amarelo de impacto
  legenda3: string[]; // legenda enquanto os arquivos são sugados
  legenda4: string[]; // legenda da cena do PRUMO
  modulo: {modulo: string; caminho: string; titulo: string; icone: string};
  fim: string[];
};

export const T = {
  janelas: 150, soco: 300, volta: 390, suga: 404, cobre: 452, prumo: 470, fim: 604, total: 754,
};

const INK = '#0F172A';
const ease = {...clamp, easing: Easing.inOut(Easing.cubic)};

const COLS = 4;
const ROWS = 5;
const CELL_W = 250;
const CELL_H = 228;
const GRID_X = (1080 - COLS * CELL_W) / 2;
const GRID_Y = 560;
const CENTRO = {x: 540, y: 1120};

export const spawnAt = (i: number, n: number) => (i === 0 ? 0 : Math.round(14 + 92 * (1 - Math.pow(1 - i / (n - 1), 2))));
export const sugaAt = (i: number) => T.suga + Math.round(i * 1.9);

// posição de cada arquivo (grade embaralhada, com bagunça)
const layout = (n: number) => {
  const cells = Array.from({length: COLS * ROWS}, (_, k) => k).filter((k) => k !== 9);
  for (let k = cells.length - 1; k > 0; k--) {
    const j = Math.floor(random(`emb${k}`) * (k + 1));
    [cells[k], cells[j]] = [cells[j], cells[k]];
  }
  const ord = [9, ...cells];
  return Array.from({length: n}, (_, i) => {
    const c = ord[i % ord.length];
    const col = c % COLS;
    const row = Math.floor(c / COLS);
    return {
      x: GRID_X + col * CELL_W + CELL_W / 2 + (random(`jx${i}`) - 0.5) * 40,
      y: GRID_Y + row * CELL_H + 70 + (random(`jy${i}`) - 0.5) * 30,
      rot: i === 0 ? 0 : (random(`r${i}`) - 0.5) * 10,
    };
  });
};

const FileIcon: React.FC<{nome: string}> = ({nome}) => {
  const ext = nome.split('.').pop()?.toUpperCase() ?? 'KML';
  return (
    <div style={{width: 236, display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
      <svg width="92" height="112" viewBox="0 0 92 112">
        <path d="M8 4 H62 L88 30 V104 a4 4 0 0 1 -4 4 H8 a4 4 0 0 1 -4 -4 V8 a4 4 0 0 1 4 -4 Z" fill="#FFFFFF" stroke="#94A3B8" strokeWidth="3" />
        <path d="M62 4 V30 H88" fill="#E2E8F0" stroke="#94A3B8" strokeWidth="3" strokeLinejoin="round" />
        <path d="M18 70 L34 52 L50 64 L72 44" fill="none" stroke="#16A34A" strokeWidth="4" strokeLinecap="round" strokeLinejoin="round" />
        <rect x="14" y="78" width="64" height="22" rx="5" fill={ext === 'KMZ' ? '#7C3AED' : '#2563EB'} />
        <text x="46" y="95" textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize="16" fill="#fff">{ext}</text>
      </svg>
      <div style={{marginTop: 8, padding: '2px 8px', borderRadius: 6, fontFamily: FONT, fontWeight: 500, fontSize: 25, lineHeight: 1.16, color: INK, textAlign: 'center', overflowWrap: 'anywhere', maxWidth: 236, textShadow: '0 1px 0 rgba(255,255,255,0.8)'}}>
        {nome.replace(/([_.(])/g, '\u200b$1')}
      </div>
    </div>
  );
};

const Cursor: React.FC<{x: number; y: number; press: number}> = ({x, y, press}) => (
  <svg width="54" height="70" viewBox="0 0 27 35" style={{position: 'absolute', left: x, top: y, transform: `scale(${1 - 0.15 * press})`, transformOrigin: '0 0', filter: 'drop-shadow(0 4px 6px rgba(0,0,0,0.35))'}}>
    <path d="M2 2 L2 27 L8.5 21 L13 32 L17.5 30 L13 19.5 L22 19.5 Z" fill="#fff" stroke="#111" strokeWidth="2" strokeLinejoin="round" />
  </svg>
);

// legenda escura com marca-texto amarelo na última linha
const DeskCaption: React.FC<{lines: string[]; at: number; out?: number}> = ({lines, at, out}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const o = out === undefined ? 1 : interpolate(frame, [out - 6, out], [1, 0], clamp);
  return (
    <div style={{position: 'absolute', top: 170, left: 40, right: 40, textAlign: 'center', fontFamily: FONT, fontWeight: 700, fontSize: 96, lineHeight: 1.2, letterSpacing: -2, color: INK, opacity: o}}>
      {lines.map((l, i) => {
        const s = spring({frame: frame - at - i * 7, fps, config: {damping: 13, mass: 0.6}});
        const last = i === lines.length - 1;
        const mark = interpolate(frame, [at + i * 7 + 8, at + i * 7 + 20], [0, 100], ease);
        return (
          <div key={i} style={{opacity: Math.min(1, s * 1.5), transform: `translateY(${(1 - s) * 40}px) scale(${0.9 + 0.1 * s})`}}>
            <span style={{padding: '0 18px', background: last ? `linear-gradient(90deg, ${C.gold} ${mark}%, transparent ${mark}%)` : 'none', borderRadius: 10}}>{l}</span>
          </div>
        );
      })}
    </div>
  );
};

const POLIS = [
  'M120 90 L420 60 L520 250 L410 420 L150 400 L70 240 Z',
  'M100 120 L440 80 L540 280 L380 440 L130 380 L60 220 Z',
  'M150 70 L400 90 L500 230 L430 410 L170 430 L90 260 Z',
];

const Janela: React.FC<{nome: string; area: string; idx: number; at: number}> = ({nome, area, idx, at}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s = spring({frame: frame - at, fps, config: {damping: 14, mass: 0.7}});
  const redAt = T.janelas + 92 + idx * 12;
  const red = interpolate(frame, [redAt, redAt + 4], [0, 1], clamp);
  const shake = frame >= redAt && frame < redAt + 12 ? Math.sin((frame - redAt) * 2.6) * 7 * (1 - (frame - redAt) / 12) : 0;
  const pos = [{x: 60, y: 560, r: -3}, {x: 180, y: 840, r: 2}, {x: 110, y: 1130, r: -1.5}][idx];
  return (
    <div style={{position: 'absolute', left: pos.x, top: pos.y, width: 820, height: 520, borderRadius: 18, overflow: 'hidden', background: '#fff', boxShadow: '0 30px 70px rgba(15,23,42,0.45)', transform: `translateY(${(1 - s) * 500}px) rotate(${pos.r}deg) scale(${0.9 + 0.1 * s})`, opacity: Math.min(1, s * 1.5), fontFamily: FONT}}>
      <div style={{height: 62, background: '#F1F5F9', borderBottom: '2px solid #E2E8F0', display: 'flex', alignItems: 'center', gap: 10, padding: '0 22px'}}>
        {['#EF4444', '#F59E0B', '#22C55E'].map((c) => <span key={c} style={{width: 18, height: 18, borderRadius: '50%', background: c, display: 'inline-block'}} />)}
        <span style={{marginLeft: 14, fontWeight: 700, fontSize: 26, color: INK}}>{nome}</span>
      </div>
      <svg width="820" height="458" viewBox="0 0 600 470" preserveAspectRatio="xMidYMid slice">
        <rect width="600" height="470" fill="#5C8C3C" />
        <path d="M0 0 L300 0 L260 210 L0 250 Z" fill="#6E9A41" />
        <path d="M330 260 L600 230 L600 470 L360 470 Z" fill="#7FA24A" />
        <path d="M-20 150 C 120 190, 200 90, 320 180 S 520 290, 660 230" fill="none" stroke="#2F6FB5" strokeWidth="12" />
        <path d={POLIS[idx]} fill="rgba(235,203,94,0.18)" stroke={C.gold} strokeWidth="6" strokeLinejoin="round" />
      </svg>
      <div style={{position: 'absolute', right: 26, top: 84, padding: '10px 26px', borderRadius: 999, fontWeight: 700, fontSize: 44, color: red > 0.5 ? '#fff' : INK, background: red > 0.5 ? '#DC2626' : '#fff', border: `4px solid ${red > 0.5 ? '#991B1B' : '#CBD5E1'}`, transform: `translateX(${shake}px) scale(${1 + 0.12 * red * (frame < redAt + 8 ? 1 : 0)})`, boxShadow: '0 10px 24px rgba(0,0,0,0.25)'}}>
        {area}
      </div>
    </div>
  );
};

const Desktop: React.FC<{p: CaosProps}> = ({p}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const n = p.arquivos.length;
  const pos = layout(n);
  const nasc = p.arquivos.map((_, i) => spawnAt(i, n));
  // cursor segue o último arquivo criado
  let k = 0;
  for (let i = 0; i < n; i++) if (frame >= nasc[i]) k = i;
  const prev = pos[Math.max(0, k - 1)];
  const cur = pos[k];
  const tt = interpolate(frame, [nasc[k], nasc[k] + 5], [0, 1], ease);
  const start = {x: 900, y: 1560};
  const f0 = interpolate(frame, [0, 10], [0, 1], ease);
  const cx = k === 0 ? start.x + (cur.x + 30 - start.x) * f0 : prev.x + 30 + (cur.x - prev.x) * tt;
  const cy = k === 0 ? start.y + (cur.y + 20 - start.y) * f0 : prev.y + 20 + (cur.y - prev.y) * tt;
  const press = frame >= 10 && frame < 16 ? 1 : 0;
  const sugando = frame >= T.suga;
  const restantes = p.arquivos.filter((_, i) => !(frame >= nasc[i]) ? false : frame < sugaAt(i) + 12).length;
  const dim = interpolate(frame, [T.janelas, T.janelas + 10, T.soco - 4, T.soco], [0, 0.42, 0.42, 0], clamp);
  // círculo do PRUMO
  const circS = spring({frame: frame - (T.suga - 10), fps, config: {damping: 12, mass: 0.7}});
  const cobre = interpolate(frame, [T.cobre, T.prumo + 4], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
  const diam = frame < T.suga - 10 ? 0 : 250 * circS + 4200 * cobre;
  const pulse = 1 + 0.05 * Math.sin(frame / 2.2) * (frame > T.suga && frame < T.cobre ? 1 : 0);
  return (
    <AbsoluteFill style={{background: 'linear-gradient(160deg, #EEF2F6 0%, #D9E2EA 100%)', overflow: 'hidden'}}>
      <svg width="1080" height="1920" style={{position: 'absolute', opacity: 0.35}}>
        {Array.from({length: 28}, (_, i) => <line key={i} x1="0" y1={i * 72} x2="1080" y2={i * 72} stroke="#C7D2DC" strokeWidth="1.5" />)}
      </svg>
      {frame < T.janelas ? <DeskCaption lines={p.gancho} at={2} out={T.janelas} /> : null}
      {p.arquivos.map((nome, i) => {
        if (frame < nasc[i]) return null;
        const s = spring({frame: frame - nasc[i], fps, config: {damping: 11, mass: 0.5}});
        const a = sugaAt(i);
        const g = interpolate(frame, [a, a + 14], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
        if (g >= 1) return null;
        const x = pos[i].x + (CENTRO.x - pos[i].x) * g;
        const y = pos[i].y + (CENTRO.y - pos[i].y) * g;
        const sel = i === 0 && frame >= 10 && frame < 40;
        return (
          <div key={nome + i} style={{position: 'absolute', left: x - 110, top: y - 60, transform: `rotate(${pos[i].rot + g * 260}deg) scale(${(0.4 + 0.6 * s) * (1 - g * 0.85)})`, opacity: Math.min(1, s * 1.6) * (1 - g * 0.3), borderRadius: 14, background: sel ? 'rgba(37,99,235,0.16)' : 'transparent', outline: sel ? '3px solid rgba(37,99,235,0.5)' : 'none', padding: 6}}>
            <FileIcon nome={nome} />
          </div>
        );
      })}
      <AbsoluteFill style={{background: `rgba(15,23,42,${dim})`}} />
      {frame >= T.volta ? <DeskCaption lines={p.legenda3} at={T.volta + 2} out={T.cobre + 6} /> : null}
      {frame >= T.janelas && frame < T.soco ? (
        <>
          <DeskCaption lines={p.legenda2} at={T.janelas + 4} />
          {p.janelas.slice(0, 3).map((j, i) => <Janela key={j.nome} nome={j.nome} area={j.area} idx={i} at={T.janelas + 12 + i * 24} />)}
        </>
      ) : null}
      {frame < T.janelas || (frame >= T.volta && !sugando) ? <Cursor x={frame < T.volta ? cx : 760} y={frame < T.volta ? cy : 1500} press={press} /> : null}
      {/* barra de tarefas */}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 96, background: 'rgba(17,24,39,0.92)', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 36px', fontFamily: FONT, color: '#fff'}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 18}}>
          <div style={{width: 46, height: 46, borderRadius: 10, background: 'rgba(255,255,255,0.14)', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
            <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="2"><path d="M3 7h6l2 2h10v10H3z" /></svg>
          </div>
          <span style={{fontWeight: 500, fontSize: 26, opacity: 0.85}}>Fazenda Boa Vista</span>
        </div>
        <span style={{fontWeight: 700, fontSize: 28, color: restantes > 9 ? '#FCA5A5' : '#fff'}}>{`${Math.max(1, restantes)} ${restantes > 1 ? 'arquivos' : 'arquivo'}`}</span>
      </div>
      {diam > 0 ? (
        <div style={{position: 'absolute', left: CENTRO.x - diam / 2, top: CENTRO.y - diam / 2, width: diam, height: diam, borderRadius: '50%', background: `radial-gradient(circle, ${C.greenGlow} 0%, ${C.green} 60%, ${C.greenDeep} 100%)`, boxShadow: '0 0 80px rgba(235,203,94,0.55)', display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${pulse})`}}>
          <Img src={staticFile('logo-branco.svg')} style={{width: 150, opacity: 1 - cobre * 2 > 0 ? 1 - cobre * 2 : 0}} />
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

// cartão amarelo: palavras batem na tela uma a uma
const Soco: React.FC<{lines: string[]}> = ({lines}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  let k = 0;
  const total = lines.reduce((a, l) => a + l.split(' ').length, 0);
  const slams = Array.from({length: total}, (_, i) => 4 + i * 7);
  const last = slams.filter((s) => frame >= s).pop() ?? -100;
  const sh = frame - last < 6 ? (6 - (frame - last)) * 2.2 : 0;
  return (
    <AbsoluteFill style={{background: C.gold, alignItems: 'center', justifyContent: 'center', transform: `translate(${sh * (last % 2 ? 1 : -1)}px, ${sh * 0.6}px)`}}>
      <div style={{position: 'absolute', top: 0, left: 0, right: 0, height: 46, background: `repeating-linear-gradient(-45deg, ${INK} 0 28px, ${C.gold} 28px 56px)`}} />
      <div style={{position: 'absolute', bottom: 0, left: 0, right: 0, height: 46, background: `repeating-linear-gradient(-45deg, ${INK} 0 28px, ${C.gold} 28px 56px)`}} />
      <div style={{fontFamily: FONT, fontWeight: 700, fontSize: 124, lineHeight: 1.08, letterSpacing: -4, color: INK, textAlign: 'center', padding: '0 50px'}}>
        {lines.map((l, i) => (
          <div key={i}>
            {l.split(' ').map((w) => {
              const at = slams[k++];
              const s = spring({frame: frame - at, fps, config: {damping: 15, mass: 0.5}});
              return (
                <span key={`${w}${at}`} style={{display: 'inline-block', margin: '0 14px', opacity: frame >= at ? 1 : 0, transform: `scale(${1.8 - 0.8 * s})`}}>
                  {w}
                </span>
              );
            })}
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

export const Caos: React.FC<CaosProps> = (p) => {
  const M = MOD[p.modulo.modulo];
  return (
    <AbsoluteFill style={{backgroundColor: C.greenDeep}}>
      <Sequence from={0} durationInFrames={T.prumo + 10}>
        <Desktop p={p} />
      </Sequence>
      <Sequence from={T.soco} durationInFrames={T.volta - T.soco}>
        <Soco lines={p.soco} />
      </Sequence>
      <Sequence from={T.prumo} durationInFrames={T.total - T.prumo}>
        <Background />
      </Sequence>
      <Sequence from={T.prumo} durationInFrames={T.fim - T.prumo + 6}>
        <SceneFade dur={T.fim - T.prumo + 6}>
          <ModuleScene cap={p.legenda4} crumb={p.modulo.caminho} icon={p.modulo.icone} title={p.modulo.titulo}>
            <M />
          </ModuleScene>
        </SceneFade>
      </Sequence>
      <Sequence from={T.fim} durationInFrames={T.total - T.fim}>
        <SceneFade dur={T.total - T.fim + 20}>
          <EndCard lines={p.fim} />
        </SceneFade>
      </Sequence>
    </AbsoluteFill>
  );
};
