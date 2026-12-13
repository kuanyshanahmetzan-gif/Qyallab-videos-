import { Composition } from "remotion";
import { QiyalLabShort, HOOK_SECONDS, CTA_SECONDS } from "./QiyalLabShort";
import { shortSchema, type ShortProps } from "./schema";
import defaultProps from "./episodes/example.json";

export const FPS = 30;

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="QiyalLabShort"
      component={QiyalLabShort}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={1}
      schema={shortSchema}
      defaultProps={defaultProps as ShortProps}
      calculateMetadata={({ props }) => {
        const scenesSeconds = props.scenes.reduce((sum, s) => sum + s.duration, 0);
        const total = HOOK_SECONDS + scenesSeconds + CTA_SECONDS;
        return { durationInFrames: Math.ceil(total * FPS) };
      }}
    />
  );
};
