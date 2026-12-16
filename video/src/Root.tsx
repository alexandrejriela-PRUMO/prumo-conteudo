import React from 'react';
import {Composition} from 'remotion';
import {Semanal, SemanalProps, duracaoTotal} from './Semanal';
import exemplo from '../exemplo.json';
import {Real, RealProps, linhaReal} from './Real';
import real from '../exemplo-real.json';

export const RemotionRoot: React.FC = () => (
  <>
  <Composition
    id="Semanal"
    component={Semanal}
    fps={30}
    width={1080}
    height={1920}
    durationInFrames={300}
    defaultProps={exemplo as SemanalProps}
    calculateMetadata={({props}) => ({durationInFrames: duracaoTotal(props.cenas)})}
  />
  <Composition
    id="Real"
    component={Real}
    fps={30}
    width={1080}
    height={1920}
    durationInFrames={600}
    defaultProps={real as unknown as RealProps}
    calculateMetadata={({props}) => ({durationInFrames: linhaReal(props).total})}
  />
  </>
);
