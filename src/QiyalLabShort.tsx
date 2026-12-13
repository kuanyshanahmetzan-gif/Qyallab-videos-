import { AbsoluteFill, Audio, Sequence, staticFile, useVideoConfig } from "remotion";
import type { ShortProps } from "./schema";
import { Hook } from "./components/Hook";
import { Scene } from "./components/Scene";
import { Subtitles } from "./components/Subtitles";
import { Cta } from "./components/Cta";
import { Brand } from "./components/Brand";

/** Басындағы тақырып және соңғы кадр ұзақтығы (секунд) */
export const HOOK_SECONDS = 2;
export const CTA_SECONDS = 2.5;

/**
 * ҚиялLab TikTok/Shorts шаблоны (1080×1920).
 * Уақыт сызығы: ілмек-тақырып → сахналар → шақыру (CTA).
 * Дауыс пен субтитрлер видеоның ең басынан (0 сек) басталады.
 */
export const QiyalLabShort: React.FC<ShortProps> = (props) => {
  const { fps } = useVideoConfig();
  const hookFrames = Math.round(HOOK_SECONDS * fps);
  const ctaFrames = Math.round(CTA_SECONDS * fps);

  let cursor = hookFrames;
  const scenes = props.scenes.map((scene, i) => {
    const frames = Math.round(scene.duration * fps);
    const from = cursor;
    cursor += frames;
    return (
      <Sequence key={i} from={from} durationInFrames={frames} name={`Сахна ${i + 1}`}>
        <Scene image={scene.image} index={i} />
      </Sequence>
    );
  });

  return (
    <AbsoluteFill
      style={{
        background: `radial-gradient(circle at 50% 30%, ${props.accentColor}55, ${props.backgroundColor} 70%)`,
      }}
    >
      {/* Ілмекте бірінші сурет фонда күңгірт тұрады */}
      <Sequence durationInFrames={hookFrames} name="Ілмек">
        {props.scenes[0]?.image ? (
          <AbsoluteFill style={{ filter: "blur(18px) brightness(0.5)" }}>
            <Scene image={props.scenes[0].image} index={0} />
          </AbsoluteFill>
        ) : null}
        <Hook text={props.hook} accent={props.accentColor} />
      </Sequence>

      {scenes}

      <Sequence from={cursor} durationInFrames={ctaFrames} name="CTA">
        <Cta text={props.cta} brand={props.brand} accent={props.accentColor} />
      </Sequence>

      <Subtitles items={props.subtitles} accent={props.accentColor} />
      <Brand text={props.brand} accent={props.accentColor} />

      {props.voiceover ? <Audio src={staticFile(props.voiceover)} /> : null}
      {props.music ? <Audio src={staticFile(props.music)} volume={props.musicVolume} loop /> : null}
    </AbsoluteFill>
  );
};
