import { AbsoluteFill, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { fontFamily } from "../font";

export const Cta: React.FC<{ text: string; brand: string; accent: string }> = ({ text, brand, accent }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 10 } });

  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", gap: 40, padding: 80 }}>
      <div style={{ fontFamily, fontWeight: 900, fontSize: 120, color: accent, transform: `scale(${pop})` }}>
        {brand}
      </div>
      <div
        style={{
          fontFamily,
          fontWeight: 800,
          fontSize: 64,
          color: "white",
          textAlign: "center",
          padding: "24px 48px",
          borderRadius: 999,
          background: accent,
          opacity: pop,
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};
