import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { fontFamily } from "../font";

export const Hook: React.FC<{ text: string; accent: string }> = ({ text, accent }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 12 } });
  const out = interpolate(frame, [durationInFrames - 8, durationInFrames], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", padding: 80, opacity: out }}>
      <div
        style={{
          fontFamily,
          fontWeight: 900,
          fontSize: 110,
          lineHeight: 1.1,
          color: "white",
          textAlign: "center",
          transform: `scale(${0.6 + 0.4 * pop})`,
          textShadow: `0 8px 0 ${accent}, 0 12px 40px rgba(0,0,0,0.6)`,
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};
