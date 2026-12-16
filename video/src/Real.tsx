import React from 'react';
import {AbsoluteFill, Img, interpolate, OffthreadVideo, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT, clamp} from './brand';
import {Background, EndCard, SceneFade} from './shared';
import {MOD, ModuleScene} from './ModulosTour';

// Reels "Real": voo de satélite (imagem real da NASA) → dado oficial → telas do Hub → fim, com legendas.
export type Legenda = {de: number; ate: number; texto: string};
export type Modulo = {modulo: string; legenda: string[]; caminho: string; titulo: string; icone: string; dur: number};
export type RealProps = {
  gancho: string[];
  rotulo: string;
  dado: {titulo: string; de: {ano: number; valor: number}; para: {ano: number; valor: number}; unidade: string; fonte: string};
  credito: string;
  sat_dur: number;
  modulos: Modulo[];
  fim: string[];
  fim_dur: number;
  legendas: Legenda[];
};

const SOBREPOE = 6;
export const linhaReal = (p: RealProps) => {
  const out: {from: number; dur: number; tipo: 'sat' | 'mod' | 'fim'; m?: Modulo}[] = [{from: 0, dur: p.sat_dur, tipo: 'sat'}];
  let t = p.sat_dur;
  for (const m of p.modulos) {
    out.push({from: t - SOBREPOE, dur: m.dur, tipo: 'mod', m});
    t = t - SOBREPOE + m.dur;
  }
  out.push({from: t - SOBREPOE, dur: p.fim_dur, tipo: 'fim'});
  return {cenas: out, total: t - SOBREPOE + p.fim_dur};
};

const SAT_QUADROS = 270;

const Gancho: React.FC<{linhas: string[]}> = ({linhas}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const sai = interpolate(frame, [92, 108], [1, 0], clamp);
  let k = 0;
  return (
    <div style={{position: 'absolute', top: 170, left: 30, right: 30, textAlign: 'center', fontFamily: FONT, fontWeight: 700, lineHeight: 1.12, letterSpacing: -1, opacity: sai}}>
      {linhas.map((l, i) => (
        <div key={i} style={{marginTop: i ? 10 : 0}}>
          {l.split(' ').map((w) => {
            const at = 6 + k++ * 5;
            const s = spring({frame: frame - at, fps, config: {damping: 13, mass: 0.6}});
            const ouro = i === linhas.length - 1;
            return (
              <span key={`${w}${at}`} style={{display: 'inline-block', margin: '0 11px', fontSize: ouro ? 96 : 84, color: ouro ? C.gold : C.white, opacity: Math.min(1, s * 1.5), transform: `translateY(${(1 - s) * 50}px) scale(${0.8 + 0.2 * s})`, textShadow: '0 6px 30px rgba(0,0,0,0.9)'}}>
                {w}
              </span>
            );
          })}
        </div>
      ))}
    </div>
  );
};

const fmt = (v: number) => v.toFixed(1).replace('.', ',');

// Cartão com o dado oficial: o número cai de um ano para o outro
const Dado: React.FC<{d: RealProps['dado']; rotulo: string}> = ({d, rotulo}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s = spring({frame: frame - 2, fps, config: {damping: 15, mass: 0.8}});
  const k = interpolate(frame, [40, 95], [0, 1], {...clamp, easing: (x) => 1 - Math.pow(1 - x, 3)});
  const valor = d.de.valor + (d.para.valor - d.de.valor) * k;
  const ano = Math.round(d.de.ano + (d.para.ano - d.de.ano) * k);
  const barra = valor / d.de.valor;
  const fonteO = interpolate(frame, [96, 110], [0, 1], clamp);
  return (
    <>
      <div style={{position: 'absolute', top: 120, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 700, fontSize: 26, letterSpacing: 5, color: C.gold, opacity: s, textShadow: '0 2px 12px rgba(0,0,0,0.9)'}}>{rotulo}</div>
      <div style={{position: 'absolute', top: 178, left: 70, right: 70, borderRadius: 30, padding: '30px 40px 32px', background: 'rgba(3,20,13,0.82)', border: '2px solid rgba(235,203,94,0.45)', boxShadow: '0 30px 80px rgba(0,0,0,0.55)', fontFamily: FONT, transform: `translateY(${(1 - s) * -80}px)`, opacity: Math.min(1, s * 1.4)}}>
        <div style={{fontWeight: 500, fontSize: 34, color: 'rgba(255,255,255,0.85)'}}>{d.titulo}</div>
        <div style={{display: 'flex', alignItems: 'baseline', gap: 18, marginTop: 6}}>
          <div style={{fontWeight: 700, fontSize: 128, lineHeight: 1, color: k > 0.02 ? C.gold : C.white, letterSpacing: -3}}>{fmt(valor)}</div>
          <div style={{fontWeight: 700, fontSize: 36, color: C.white, lineHeight: 1.15, whiteSpace: 'pre-line'}}>{d.unidade}</div>
        </div>
        <div style={{display: 'flex', alignItems: 'center', gap: 20, marginTop: 20}}>
          <div style={{fontWeight: 700, fontSize: 40, color: C.white, width: 110}}>{ano}</div>
          <div style={{flex: 1, height: 22, borderRadius: 11, background: 'rgba(255,255,255,0.14)', overflow: 'hidden'}}>
            <div style={{width: `${barra * 100}%`, height: '100%', borderRadius: 11, background: `linear-gradient(90deg, #4E8C3A, ${C.gold})`}} />
          </div>
        </div>
        <div style={{fontWeight: 500, fontSize: 22, color: 'rgba(255,255,255,0.65)', marginTop: 16, opacity: fonteO}}>{d.fonte}</div>
      </div>
    </>
  );
};

const Satelite: React.FC<{p: RealProps}> = ({p}) => {
  const frame = useCurrentFrame();
  const hold = interpolate(frame, [SAT_QUADROS, p.sat_dur], [1, 1.05], clamp);
  const credO = interpolate(frame, [20, 40], [0, 1], clamp);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{transform: `scale(${hold})`}}>
        <Img src={staticFile('satelite_fim.jpg')} style={{position: 'absolute', width: 1080, height: 1920}} />
        <Sequence durationInFrames={SAT_QUADROS}>
          <OffthreadVideo src={staticFile('satelite.mp4')} muted style={{position: 'absolute', width: 1080, height: 1920}} />
        </Sequence>
      </AbsoluteFill>
      {/* faixa de varredura do satélite */}
      {frame > 200 ? (
        <div style={{position: 'absolute', left: 0, right: 0, height: 160, top: interpolate(frame, [200, 290], [-160, 1920], clamp), background: 'linear-gradient(180deg, rgba(52,211,153,0) 0%, rgba(52,211,153,0.28) 50%, rgba(52,211,153,0) 100%)'}} />
      ) : null}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.35) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 70%, rgba(0,0,0,0.55) 100%)'}} />
      <Gancho linhas={p.gancho} />
      <Sequence from={112}>
        <Dado d={p.dado} rotulo={p.rotulo} />
      </Sequence>
      <div style={{position: 'absolute', bottom: 40, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 500, fontSize: 20, color: 'rgba(255,255,255,0.6)', opacity: credO}}>{p.credito}</div>
    </AbsoluteFill>
  );
};

// Legendas da narração: palavra atual em dourado
const Legendas: React.FC<{itens: Legenda[]}> = ({itens}) => {
  const frame = useCurrentFrame();
  const l = itens.find((x) => frame >= x.de && frame < x.ate);
  if (!l) return null;
  const palavras = l.texto.split(' ');
  const prog = (frame - l.de) / Math.max(1, l.ate - l.de - 8);
  const atual = Math.min(palavras.length - 1, Math.floor(prog * palavras.length));
  const entra = interpolate(frame - l.de, [0, 5], [0, 1], clamp);
  return (
    <div style={{position: 'absolute', left: 60, right: 60, top: 1470, display: 'flex', justifyContent: 'center', opacity: entra}}>
      <div style={{background: 'rgba(0,0,0,0.62)', borderRadius: 22, padding: '18px 30px', textAlign: 'center', fontFamily: FONT, fontWeight: 700, fontSize: 48, lineHeight: 1.25, color: C.white}}>
        {palavras.map((w, i) => (
          <span key={i} style={{color: i === atual ? C.gold : i < atual ? C.white : 'rgba(255,255,255,0.72)'}}>
            {w}
            {i < palavras.length - 1 ? ' ' : ''}
          </span>
        ))}
      </div>
    </div>
  );
};

export const Real: React.FC<RealProps> = (p) => {
  const {cenas} = linhaReal(p);
  return (
    <AbsoluteFill style={{backgroundColor: C.greenDeep}}>
      <Sequence from={p.sat_dur - 20}>
        <Background />
      </Sequence>
      {cenas.map((s, i) => (
        <Sequence key={i} from={s.from} durationInFrames={s.dur}>
          <SceneFade dur={i === cenas.length - 1 ? s.dur + 20 : s.dur} noIn={i === 0}>
            {s.tipo === 'sat' ? (
              <Satelite p={p} />
            ) : s.tipo === 'fim' ? (
              <EndCard lines={p.fim} />
            ) : (
              (() => {
                const M = MOD[s.m!.modulo];
                return (
                  <ModuleScene cap={s.m!.legenda} crumb={s.m!.caminho} icon={s.m!.icone} title={s.m!.titulo}>
                    <M />
                  </ModuleScene>
                );
              })()
            )}
          </SceneFade>
        </Sequence>
      ))}
      <Legendas itens={p.legendas} />
    </AbsoluteFill>
  );
};
